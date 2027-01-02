import base64
import io
import json
import re
import tempfile
import unittest
from email.message import EmailMessage
from pathlib import Path
from unittest.mock import Mock, patch

import requests
from PIL import Image, ImageDraw, ImageFont

from shekel import create_app, ocr, storage


def photo():
    image = Image.new("RGB", (450, 630), "#a6a6a6")
    pen = ImageDraw.Draw(image)
    pen.polygon([(77, 45), (401, 70), (375, 575), (54, 598)], fill="#ececec")
    for y in range(114, 490, 28):
        pen.line(((108, y), (330, y + 7)), fill="#333", width=3)
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return buffer.getvalue()


HEBREW_ANNOTATION = {
    "merchant": "שופרסל דיל", "date": "2026-05-21", "total": "14.90", "discount": "1.00",
    "items": [
        {"name": "חלב 3%", "barcode": "012345678905", "quantity": "1", "quantity_unit": "piece", "unit_price": None,
         "gross_amount": "6.90", "net_amount": None, "discount": None},
        {"name": "מלפפון", "quantity": "2", "quantity_unit": "piece", "unit_price": "4.50",
         "gross_amount": None, "net_amount": None, "discount": None},
    ],
}
RECEIPT_METADATA = {
    "store_address": "הרצל 12, חיפה", "store_phone": "04-1234567",
    "receipt_number": "000014", "tax_invoice_number": "TX-018", "purchase_time": "9:15:32",
    "cashier": "נועה", "subtotal": "15.90", "tax_total": "2.27", "discount_total": "-1.00",
    "amount_paid": "15.90", "change": "1.00",
    "payments": [{"method": "cash", "amount": "10.00"}, {"method": "credit_card", "amount": "5.90"}],
}


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.database = Path(self.tempdir.name) / "tracker.sqlite3"
        self.app = create_app({"TESTING": True, "DATABASE": self.database})
        self.client = self.app.test_client()
        self.headers = {"X-Shekel-Request": "1"}

    def draft(self):
        return ocr._draft_from_annotation(HEBREW_ANNOTATION)

    def save(self, draft):
        return self.client.post("/api/receipts", json=draft, headers=self.headers)

    def test_frontend_loads_scripts_and_styles_from_one_release(self):
        with self.client.get("/") as page:
            self.assertEqual(page.status_code, 200)
            self.assertEqual(page.headers["Cache-Control"], "no-store")
            urls = re.findall(r'"(/static/releases/[a-f0-9]{16}/)([^"/]+)"', page.text)
        self.assertEqual({filename for _, filename in urls}, {"style.css", "app.js", "launch.js"})
        prefixes = {prefix for prefix, _ in urls}
        self.assertEqual(len(prefixes), 1)
        prefix = prefixes.pop()
        for filename in ("style.css", "app.js", "launch.js", "pull-to-refresh.js", "icons/storefront.png"):
            with self.client.get(prefix + filename) as asset:
                self.assertEqual(asset.status_code, 200, filename)
        self.assertEqual(self.client.get("/static/releases/old/app.js").status_code, 404)

    def test_edit_saved_receipt_updates_detail_and_spending_in_place(self):
        draft = self.draft()
        draft.update(requestId="a" * 32, importFingerprint="b" * 64, metadata={"receipt_number": "001"})
        receipt_id = self.save(draft).json["id"]
        path = f"/api/receipts/{receipt_id}"
        edited = {
            "merchant": "Updated market", "date": "2026-06-03", "total": "8.50",
            "metadata": {"payments": [{"method": "cash", "amount": "8.50"}]},
            "items": [{"name": "Apples", "quantity": "1", "amount": "8.50", "category": "produce"}],
        }
        before = self.client.get(path).json
        self.assertEqual(self.client.put(path, json=edited).status_code, 403)
        self.assertEqual(self.client.put(path, json={**edited, "items": []}, headers=self.headers).status_code, 422)
        self.assertEqual(self.client.get(path).json, before)
        for _ in range(2):
            response = self.client.put(path, json=edited, headers=self.headers)
            self.assertEqual((response.status_code, response.json), (200, {"id": receipt_id}))
        self.assertEqual(self.save(draft).json["id"], receipt_id)
        self.assertEqual(self.save({**draft, "requestId": "c" * 32}).status_code, 409)
        updated = self.client.get(path).json
        self.assertEqual((updated["merchant"], updated["purchased_on"], updated["total"]), ("Updated market", "2026-06-03", 850))
        self.assertEqual(updated["metadata"], {"payments": [{"method": "cash", "amount": 850}]})
        self.assertEqual([item["name"] for item in updated["items"]], ["Apples"])
        self.assertEqual([product["name"] for product in self.client.get("/api/products").json], ["Apples"])
        self.assertEqual([receipt["id"] for receipt in self.client.get("/api/receipts").json], [receipt_id])
        self.assertEqual(self.client.get("/api/journal?month=2026-05").json["total"], 0)
        self.assertEqual(self.client.get("/api/journal?month=2026-06").json["total"], 850)
        self.client.delete(path, headers=self.headers)
        self.assertEqual(self.client.put(path, json=edited, headers=self.headers).status_code, 404)

    def test_receipt_photo_storage_resize_replace_and_delete(self):
        output = io.BytesIO()
        exif = Image.Exif()
        exif[274] = 6
        Image.new("RGB", (3400, 1000), "white").save(output, "JPEG", exif=exif)
        original = output.getvalue()
        draft = {**self.draft(), "requestId": "a" * 32}

        def with_photo(endpoint, payload, method="POST"):
            return self.client.open(endpoint, method=method, headers=self.headers, data={
                "draft": (io.BytesIO(json.dumps(draft).encode()), "receipt.json"),
                "photo": (io.BytesIO(payload), "test-image"),
            })

        self.assertEqual(with_photo("/api/receipts", b"invalid").status_code, 422)
        self.assertEqual(self.client.get("/api/receipts").json, [])
        saved = with_photo("/api/receipts", original)
        self.assertEqual(saved.status_code, 201, saved.json)
        receipt_id = saved.json["id"]
        path = f"/api/receipts/{receipt_id}"
        self.assertEqual(with_photo("/api/receipts", original).json, {"id": receipt_id})
        self.assertTrue(self.client.get(path).json["has_photo"])
        persisted = self.client.get(f"{path}/photo")
        self.assertEqual((persisted.mimetype, persisted.headers["Cache-Control"]), ("image/jpeg", "no-store"))
        with Image.open(io.BytesIO(persisted.data)) as jpeg:
            self.assertEqual(jpeg.size, (941, 3200))
            self.assertFalse(jpeg.getexif())
        self.assertEqual(self.client.put(path, json=draft, headers=self.headers).status_code, 200)
        self.assertEqual(self.client.get(f"{path}/photo").data, persisted.data)
        self.assertEqual(with_photo(path, photo(), "PUT").status_code, 200)
        with Image.open(io.BytesIO(self.client.get(f"{path}/photo").data)) as jpeg:
            self.assertEqual(jpeg.size, (450, 630))
        self.assertEqual(self.client.delete(path, headers=self.headers).status_code, 204)
        self.assertEqual(self.client.get(f"{path}/photo").status_code, 404)

    def test_email_import_returns_attached_receipt_photo(self):
        email = EmailMessage()
        email.set_content("Your receipt is attached.")
        email.add_attachment(photo(), maintype="image", subtype="png", filename="receipt.png")
        with patch.object(ocr, "scan", return_value=self.draft()):
            response = self.client.post("/api/import-receipt", headers=self.headers, data={
                "receipt": (io.BytesIO(email.as_bytes()), "receipt.eml"),
            })
        self.assertEqual(response.status_code, 200, response.json)
        with Image.open(io.BytesIO(base64.b64decode(response.json["photoPreview"]))) as jpeg:
            self.assertEqual((jpeg.format, jpeg.size), ("JPEG", (450, 630)))

    def test_hebrew_fixture_validates_saves_and_aggregates(self):
        draft = self.draft()
        self.assertEqual((draft["merchant"], draft["date"], draft["total"]), ("שופרסל דיל", "2026-05-21", "14.90"))
        self.assertEqual([item["quantity"] for item in draft["items"]], ["1", "2"])
        saved = self.save(draft)
        self.assertEqual(saved.status_code, 201, saved.json)
        journal = self.client.get("/api/journal?month=2026-05").json
        self.assertEqual(journal["total"], 1490)
        self.assertEqual(journal["stores"][0]["merchant"], "שופרסל דיל")
        self.assertEqual(journal["receipts"][0]["item_count"], 2)
        self.assertEqual({row["category"]: row["total"] for row in journal["categories"]},
                         {"produce": 900, "dairy": 690, "discount": -100})
        self.assertEqual(self.client.get("/api/journal?month=2026-06").json["total"], 0)
        product, = self.client.get("/api/products?q=מלפפון").json
        price, = self.client.get(f"/api/products/{product['id']}/prices").json
        self.assertEqual((price["amount"], price["quantity"], price["quantity_unit"], price["unit_price"]),
                         (900, "2", "piece", 450))
        details = self.client.get(f"/api/receipts/{saved.json['id']}").json
        self.assertEqual(details["items"][0]["name"], "חלב 3%")
        self.assertEqual(details["items"][0]["barcode"], "012345678905")
        self.assertEqual(details["items"][0]["unit_price"], 690)
        self.assertIsNone(details["items"][1]["barcode"])

    def test_structured_receipt_preserves_weight_and_item_discount(self):
        annotation = {
            "merchant": "מחסני השוק", "date": "21/05/2026", "total": "10,00", "discount": None,
            "items": [{"name": "\u200fעגבניות", "quantity": "0.750", "quantity_unit": "kg", "unit_price": "16",
                       "gross_amount": None, "net_amount": "10.00", "discount": "2.00"}],
        }
        draft = ocr._draft_from_annotation(annotation)
        self.assertEqual(draft["discount"], "0.00")
        self.assertEqual(draft["date"], "2026-05-21")
        self.assertEqual(draft["items"][0], {"name": "עגבניות", "barcode": None, "quantity": "0.75", "quantity_unit": "kg",
                                           "unit_price": "16.00", "amount": "12.00", "discount": "2.00"})
        saved = self.save(draft)
        self.assertEqual(saved.status_code, 201)
        details = self.client.get(f"/api/receipts/{saved.json['id']}").json
        item, = details["items"]
        self.assertEqual((item["quantity"], item["quantity_unit"], item["unit_price"], item["amount"], item["discount"]),
                         ("0.75", "kg", 1600, 1200, 200))

    def test_four_pieces_keep_printed_price_and_line_total_separate(self):
        draft = {
            "merchant": "מכולת", "date": "2026-05-21", "total": "13.00",
            "items": [{"name": "לחמניות", "quantity": "4", "quantity_unit": "piece",
                       "unit_price": "3.50", "amount": "14.00", "discount": "1.00"}],
        }
        saved = self.save(draft)
        self.assertEqual(saved.status_code, 201, saved.json)
        item, = self.client.get(f"/api/receipts/{saved.json['id']}").json["items"]
        self.assertEqual((item["quantity"], item["quantity_unit"], item["unit_price"], item["amount"]),
                         ("4", "piece", 350, 1400))
        self.assertEqual(self.client.get("/api/journal?month=2026-05").json["total"], 1300)
        draft["items"][0]["quantity_unit"] = "pound"
        self.assertEqual(self.save(draft).json["error"], "invalid_quantity_unit")

    def test_migration_keeps_legacy_receipt_items_with_unknown_units_and_rates(self):
        legacy_path = self.database.parent / "legacy.sqlite3"
        with storage.connect(legacy_path) as db:
            db.executescript(storage.SCHEMA.replace("    quantity_unit TEXT,\n    unit_price INTEGER,\n    barcode TEXT,\n", ""))
            db.execute("DROP TABLE receipt_metadata")
            db.execute("INSERT INTO receipts VALUES (1, 'Market', 'market', '2026-05-21', 690, 0, 0)")
            db.execute("INSERT INTO products VALUES (1, 'Milk', 'milk', 'dairy')")
            db.execute("INSERT INTO items VALUES (1, 1, 1, 'Milk', 'dairy', '1', 690, 0)")
        storage.initialize(legacy_path)
        storage.initialize(legacy_path)
        item, = storage.detail(legacy_path, 1)["items"]
        self.assertEqual((item["quantity"], item["amount"], item["quantity_unit"], item["unit_price"]),
                         ("1", 690, None, None))
        self.assertIsNone(item["barcode"])
        self.assertEqual(storage.detail(legacy_path, 1)["metadata"], {})
        self.assertEqual(storage.prices(legacy_path, 1)[0]["amount"], 690)

    def test_extracted_receipt_metadata_and_split_payments_are_saved(self):
        draft = ocr._draft_from_annotation({**HEBREW_ANNOTATION, "metadata": RECEIPT_METADATA})
        self.assertEqual(draft["metadata"]["purchase_time"], "09:15:32")
        self.assertEqual(draft["metadata"]["discount_total"], "1.00")
        draft["requestId"] = "b" * 32
        saved = self.save(draft)
        self.assertEqual(saved.status_code, 201, saved.json)
        self.assertEqual(self.save(draft).json, saved.json)

        response = self.client.get(f"/api/receipts/{saved.json['id']}").json
        self.assertEqual(response["metadata"], {
            **RECEIPT_METADATA, "purchase_time": "09:15:32",
            "subtotal": 1590, "tax_total": 227, "discount_total": 100, "amount_paid": 1590, "change": 100,
            "payments": [{"method": "cash", "amount": 1000}, {"method": "credit_card", "amount": 590}],
        })
        journal = self.client.get("/api/journal?month=2026-05").json
        self.assertEqual(journal["total"], 1490)
        self.assertNotIn("metadata", journal["receipts"][0])
        draft["metadata"]["cashier"] = "אור"
        self.assertEqual(self.save(draft).json["error"], "receipt_already_saved")

    def test_invalid_metadata_is_rejected_before_saving(self):
        for metadata, error in [
            ({"purchase_time": "25:00"}, "invalid_purchase_time"),
            ({"receipt_number": 14}, "invalid_receipt_details"),
            ({"payments": [{"method": "unknown", "amount": "1.00"}]}, "invalid_payment"),
            ({"change": "-1.00"}, "invalid_money"),
        ]:
            with self.subTest(metadata=metadata):
                response = self.save({**self.draft(), "metadata": metadata})
                self.assertEqual((response.status_code, response.json["error"]), (422, error))
        self.assertEqual(self.client.get("/api/journal?month=2026-05").json["receipts"], [])

    def test_unreadable_fields_stay_blank_for_review(self):
        draft = ocr._draft_from_annotation({
            "merchant": "שופרסל", "date": None, "total": None, "discount": None,
            "items": [{"name": "חלב", "quantity": None, "unit_price": "6.90",
                       "gross_amount": None, "net_amount": None, "discount": None}],
        })
        self.assertEqual((draft["date"], draft["total"]), ("", None))
        self.assertEqual((draft["items"][0]["quantity"], draft["items"][0]["amount"]), ("", None))

    def test_mismatched_total_saves_with_an_adjustment(self):
        draft = self.draft()
        draft["total"] = "15.40"
        self.assertEqual(self.save(draft).status_code, 201)
        journal = self.client.get("/api/journal?month=2026-05").json
        self.assertEqual(journal["total"], 1540)
        self.assertEqual(journal["categories"][-1], {"category": "adjustment", "total": 50})

    def test_save_retry_returns_original_receipt(self):
        draft = {**self.draft(), "requestId": "a" * 32}
        first = self.save(draft)
        self.assertEqual(first.status_code, 201)
        self.assertEqual(self.save(draft).json, first.json)
        draft["merchant"] = "Store two"
        self.assertEqual(self.save(draft).json["error"], "receipt_already_saved")
        self.assertEqual(len(self.client.get("/api/journal?month=2026-05").json["receipts"]), 1)

    def test_normalizes_product_and_remembers_category(self):
        draft = self.draft()
        draft["items"][0]["category"] = "pantry"
        self.assertEqual(self.save(draft).status_code, 201)
        draft["items"][0]["name"] = "חָלָב   3%"
        draft["date"] = "2026-05-22"
        del draft["items"][0]["category"]
        self.assertEqual(self.save(draft).status_code, 201)
        item, = self.client.get("/api/products?q=חלב").json
        self.assertEqual((item["category"], item["purchases"]), ("pantry", 2))

    def test_barcode_identity_and_hebrew_alias_search(self):
        def product(day, merchant, name, barcode=None):
            draft = {"merchant": merchant, "date": f"2026-05-{day:02}", "total": "10",
                     "items": [{"name": name, "barcode": barcode, "quantity": "1", "amount": "10"}]}
            saved = self.save(draft)
            self.assertEqual(saved.status_code, 201, saved.json)
            return storage.detail(self.database, saved.json["id"])["items"][0]["product_id"]

        milk = product(1, "Store A", "חלב תנובה 3%", "012345678905")
        self.assertEqual(milk, product(2, "Store B", "ח' תנ' 1 ל׳", "0012345678905"))
        self.assertNotEqual(milk, product(3, "Store A", "חלב תנובה 3%", "012345678912"))
        self.assertNotEqual(milk, product(4, "Store A", "חלב תנובה 3%"))
        self.assertEqual(self.client.get("/api/products", query_string={"q": "ח' תנ'"}).json[0]["id"], milk)
        self.assertEqual(self.client.get("/api/products?q=00012345678905").json[0]["purchases"], 2)
        rice = product(6, "Store A", "אורז 500 גר׳")
        self.assertEqual(rice, product(7, "Store B", "אוֹרֶז 500גרם"))
        self.assertNotEqual(rice, product(8, "Store B", "אורז 550 גרם"))
        self.assertNotEqual(product(9, "Store A", "חלב 1.5%"), product(10, "Store A", "חלב 15%"))
        self.assertNotEqual(product(11, "Store A", "גבינה 5%"), product(12, "Store A", "גבינה 5"))
        self.assertNotEqual(product(13, "Store A", "עגבניות", "2000000000008"),
                            product(14, "Store B", "עגבניות", "2000000000008"))

    def test_product_migration_repairs_old_name_groups_and_preserves_receipts(self):
        with storage.connect(self.database) as db:
            db.execute("PRAGMA user_version=0")
            db.executemany("INSERT INTO products VALUES(?,?,?,?)", [
                (1, "חלב 3%", "חלב 3", "other"), (2, "חלב תנובה", "חלב תנובה", "dairy"),
            ])
            for receipt_id, product_id, name, barcode, category in [
                (1, 1, "חלב 3%", "012345678905", "other"),
                (2, 1, "חלב 3%", "012345678912", "dairy"),
                (3, 2, "חלב תנובה", "012345678905", "dairy"),
            ]:
                db.execute("INSERT INTO receipts VALUES(?, 'Market', 'market', '2026-05-21', 700, 0, 0)",
                           (receipt_id,))
                db.execute(
                    """INSERT INTO items(receipt_id,product_id,name,barcode,category,quantity,amount,discount)
                    VALUES(?,?,?,?,?,'1',700,0)""", (receipt_id, product_id, name, barcode, category),
                )
        storage.initialize(self.database)
        storage.initialize(self.database)
        first, second, third = [storage.detail(self.database, index)["items"][0] for index in (1, 2, 3)]
        self.assertEqual(first["product_id"], third["product_id"])
        self.assertNotEqual(first["product_id"], second["product_id"])
        self.assertEqual((first["category"], third["name"], third["amount"]), ("dairy", "חלב תנובה", 700))
        with storage.connect(self.database) as db:
            self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_identical_receipts_save_separately_and_retries_return_the_same_id(self):
        draft = {**self.draft(), "requestId": "1" * 32, "metadata": {"receipt_number": "123"}}
        first = self.save(draft)
        self.assertEqual(first.status_code, 201)
        copy = {**draft, "requestId": "2" * 32}
        second = self.save(copy)
        self.assertEqual(second.status_code, 201)
        self.assertNotEqual(second.json["id"], first.json["id"])
        self.assertEqual(self.save(copy).json, second.json)
        self.assertEqual(len(self.client.get("/api/receipts").json), 2)

    def test_receipt_history_keeps_both_months_and_original_line_items(self):
        first_id = self.save({**self.draft(), "merchant": "First Market"}).json["id"]
        first = self.client.get(f"/api/receipts/{first_id}").json
        second_id = self.save({**self.draft(), "date": "2026-04-22", "merchant": "Second Market"}).json["id"]
        history = self.client.get("/api/receipts").json
        self.assertEqual([(row["id"], row["item_count"]) for row in history], [(first_id, 2), (second_id, 2)])
        self.assertEqual(self.client.get(f"/api/receipts/{first_id}").json, first)
        filtered = self.client.get("/api/receipts?month=2026-05").json
        self.assertEqual([row["id"] for row in filtered], [first_id])
        self.assertEqual(self.client.get("/api/receipts?month=2026-13").status_code, 400)
        overview = self.client.get("/api/journal?month=2026-05&compare=2026-04").json
        self.assertEqual([row["id"] for row in overview["receipts"]], [first_id])
        self.assertEqual([row["id"] for row in overview["recent_receipts"]], [second_id, first_id])
        self.assertEqual(overview["total"], first["total"])

    def test_delete_receipt_removes_related_data_and_keeps_shared_products(self):
        first = {**self.draft(), "requestId": "d" * 32, "metadata": {"receipt_number": "123"}}
        first_id = self.save(first).json["id"]
        first_details = self.client.get(f"/api/receipts/{first_id}").json
        shared, exclusive = (item["product_id"] for item in first_details["items"])
        remaining_line = {**first["items"][0], "name": "חלב תנובה", "category": "dairy", "amount": "8.00"}
        second = {**first, "requestId": "e" * 32, "date": "2026-05-24", "total": "8.00", "discount": "0",
                  "items": [remaining_line]}
        second_id = self.save(second).json["id"]
        second_details = self.client.get(f"/api/receipts/{second_id}").json
        self.client.post("/api/budgets?month=2026-05", headers=self.headers, json={"overall": "20.00"})

        url = f"/api/receipts/{first_id}"
        self.assertEqual(self.client.delete(url).status_code, 403)
        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.delete(url, headers=self.headers).status_code, 204)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.get(f"/api/receipts/{second_id}").json, second_details)
        self.assertEqual(self.save(second).json["id"], second_id)
        self.assertEqual([receipt["id"] for receipt in self.client.get("/api/receipts").json], [second_id])
        history = self.client.get(f"/api/products/{shared}/prices").json
        self.assertEqual([(row["purchased_on"], row["amount"]) for row in history], [("2026-05-24", 800)])
        self.assertEqual(self.client.get(f"/api/products/{exclusive}/prices").json, [])
        product, = self.client.get("/api/products").json
        self.assertEqual((product["id"], product["name"], product["category"]), (shared, "חלב תנובה", "dairy"))
        overview = self.client.get("/api/journal?month=2026-05&compare=2026-04").json
        self.assertEqual(overview["total"], 800)
        self.assertEqual(overview["budgets"][0]["spent"], 800)
        with storage.connect(self.database) as db:
            for table in ("receipt_metadata", "items", "save_requests"):
                self.assertIsNone(db.execute(f"SELECT 1 FROM {table} WHERE receipt_id=?", (first_id,)).fetchone())
            self.assertIsNone(db.execute("SELECT 1 FROM products WHERE id=?", (exclusive,)).fetchone())
            self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_deleted_receipt_ids_stay_retired_after_restart(self):
        receipt_id = self.save(self.draft()).json["id"]
        url = f"/api/receipts/{receipt_id}"
        self.assertEqual(self.client.delete(url, headers=self.headers).status_code, 204)
        storage.initialize(self.database)
        next_id = self.save(self.draft()).json["id"]
        self.assertGreater(next_id, receipt_id)
        self.assertEqual(self.client.delete(url, headers=self.headers).status_code, 204)
        self.assertEqual(self.client.get(f"/api/receipts/{next_id}").status_code, 200)

    def test_delete_all_data_resets_receipts_products_budgets_and_preferences(self):
        draft = {**self.draft(), "requestId": "f" * 32, "metadata": {"receipt_number": "123"}}
        receipt_id = self.save(draft).json["id"]
        self.client.post("/api/settings", headers=self.headers, json={"language": "he", "theme": "dark"})
        self.client.post("/api/budgets?month=2026-05", headers=self.headers, json={"overall": "50", "dairy": "10"})

        endpoint = "/api/settings/data"
        self.assertEqual(self.client.delete(endpoint).status_code, 403)
        self.assertEqual(self.client.get(f"/api/receipts/{receipt_id}").status_code, 200)
        expected = {"language": "en", "theme": "light", "scan_model": "mistral-ocr-4-1"}
        response = self.client.delete(endpoint, headers=self.headers)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, expected)
        self.assertEqual(self.client.get("/api/settings").json, expected)
        self.assertEqual(self.client.get(f"/api/receipts/{receipt_id}").status_code, 404)
        for url in ("/api/receipts", "/api/products", "/api/budgets?month=2026-05"):
            self.assertEqual(self.client.get(url).json, [])
        overview = self.client.get("/api/journal?month=2026-05&compare=2026-04").json
        self.assertEqual((overview["total"], overview["recent_receipts"]), (0, []))
        with storage.connect(self.database) as db:
            for table in ("receipt_metadata", "items", "save_requests", "products", "preferences"):
                self.assertEqual(db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0], 0)
            self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])
        self.assertEqual(self.client.delete(endpoint, headers=self.headers).status_code, 200)
        self.assertGreater(self.save(draft).json["id"], receipt_id)

    def test_price_report_compares_store_rates_and_applies_line_discounts(self):
        for merchant, date, amounts in [
            ("Market A", "2026-04-20", [("8", "0")]),
            ("Market A", "2026-05-20", [("9", "1"), ("10", "0")]),
            ("Market B", "2026-05-21", [("7", "1")]),
        ]:
            draft = {"merchant": merchant, "date": date, "total": str(sum(int(a) - int(d) for a, d in amounts)),
                     "items": [{"name": "חלב", "barcode": "012345678905", "quantity": "1",
                                "quantity_unit": "piece", "unit_price": amount,
                                "amount": amount, "discount": discount} for amount, discount in amounts]}
            self.assertEqual(self.save(draft).status_code, 201)
        milk, = self.client.get("/api/products").json
        report = self.client.get(f"/api/products/{milk['id']}/prices?summary=1").json
        self.assertEqual({row["merchant"]: row["effective_rate"] for row in report["stores"]},
                         {"Market A": 900, "Market B": 600})
        by_store = {row["merchant"]: row for row in report["stores"]}
        self.assertEqual((by_store["Market A"]["previous_rate"], by_store["Market A"]["rate_change"]), (800, 100))
        self.assertIsNone(by_store["Market B"]["previous_rate"])
        self.assertEqual([(row["effective_rate"], row["rate_change"], row["discount"]) for row in report["history"]],
                         [(600, None, 100), (1000, 200, 0), (800, 0, 100), (800, None, 0)])
        by_weight = {"merchant": "Market A", "date": "2026-05-21", "total": "10",
                     "items": [{"name": "חלב", "barcode": "012345678905", "quantity": "0.5",
                                "quantity_unit": "kg", "amount": "10"}]}
        self.assertEqual(self.save(by_weight).status_code, 201)
        report = self.client.get(f"/api/products/{milk['id']}/prices?summary=1").json
        self.assertEqual({(row["merchant"], row["quantity_unit"]): row["effective_rate"] for row in report["stores"]},
                         {("Market A", "piece"): 900, ("Market B", "piece"): 600, ("Market A", "kg"): 2000})
        self.assertIsNone(report["history"][0]["rate_change"])

    def test_product_store_price_updates_after_saved_scan_in_purchase_time_order(self):
        def scan_purchase(store, name, time, amount):
            draft = {"merchant": store, "date": "2026-05-20", "total": amount,
                     "metadata": {"purchase_time": time},
                     "items": [{"name": name, "barcode": "012345678905", "quantity": "1",
                                "quantity_unit": "piece", "amount": amount}]}
            with patch.object(ocr, "scan", return_value=draft):
                upload = {"receipt": (io.BytesIO(photo() + f"{store}{time}".encode()), "receipt.png")}
                result = self.client.post("/api/scan", data=upload, headers=self.headers)
            self.assertEqual(result.status_code, 200, result.json)
            saved = self.save(result.json)
            self.assertEqual(saved.status_code, 201, saved.json)

        def store_prices():
            product, = self.client.get("/api/products").json
            response = self.client.get(f"/api/products/{product['id']}/prices?summary=1")
            return {row["merchant"]: row for row in response.json["stores"]}

        scan_purchase("Market A", "חלב", "09:00", "8.00")
        scan_purchase("Market B", "חלב", "11:00", "5.00")
        scan_purchase("Market A", "חלב 3%", "16:00", "9.50")
        latest = store_prices()["Market A"]
        self.assertEqual((latest["effective_rate"], latest["previous_rate"], latest["rate_change"]), (950, 800, 150))
        self.assertEqual((latest["previous_date"], latest["previous_time"]), ("2026-05-20", "09:00"))

        scan_purchase("Market A", "חלב", "12:00", "10.00")
        stores = store_prices()
        latest = stores["Market A"]
        self.assertEqual((latest["purchase_time"], latest["previous_time"]), ("16:00", "12:00"))
        self.assertEqual((latest["effective_rate"], latest["previous_rate"], latest["rate_change"]), (950, 1000, -50))
        self.assertIsNone(stores["Market B"]["rate_change"])

    def test_product_category_filter_lists_all_matches_and_combines_with_search(self):
        items = [{"name": f"Snack {index:03}", "quantity": "1", "amount": "1", "category": "snacks"}
                 for index in range(105)]
        items.append({"name": "Milk", "quantity": "1", "amount": "1", "category": "dairy",
                      "barcode": "012345678905"})
        self.assertEqual(self.save({"merchant": "Market", "date": "2026-05-01", "total": "106",
                                    "items": items}).status_code, 201)
        self.assertEqual(len(self.client.get("/api/products").json), 106)
        snacks = self.client.get("/api/products?category=snacks").json
        self.assertEqual([row["name"] for row in snacks], [item["name"] for item in items[:-1]])
        milk, = self.client.get("/api/products?category=dairy&q=012345678905").json
        self.assertEqual(milk["name"], "Milk")
        self.assertEqual(self.client.get("/api/products?category=snacks&q=012345678905").json, [])
        self.assertEqual(self.client.get("/api/products?category=snacks&q=104").json, [snacks[-1]])
        self.assertEqual(self.client.get("/api/products?category=unknown").status_code, 400)

    def test_supermarket_comparison_filters_products_and_returns_dated_recorded_lows(self):
        for day, merchant, name, price in [
            (1, "Market A", "Milk", "5"), (2, "Market B", "Milk", "7"),
            (3, "Market A", "Milk", "8"), (3, "Market A", "Bread", "4"),
        ]:
            draft = {"merchant": merchant, "date": f"2026-05-0{day}", "total": price,
                     "items": [{"name": name, "quantity": "1", "quantity_unit": "piece", "amount": price}]}
            self.assertEqual(self.save(draft).status_code, 201)
        product, = self.client.get("/api/products?compare=1").json
        self.assertEqual(product["name"], "Milk")
        self.assertEqual(self.client.get("/api/products?compare=1&category=dairy").json, [product])
        self.assertEqual(self.client.get("/api/products?compare=1&category=pantry").json, [])
        stores = self.client.get(f"/api/products/{product['id']}/prices?summary=1").json["stores"]
        first = next(row for row in stores if row["merchant"] == "Market A")
        self.assertEqual((first["effective_rate"], first["purchased_on"], first["recorded_low"], first["recorded_low_date"]),
                         (800, "2026-05-03", 500, "2026-05-01"))

    def test_comparison_groups_store_codes_and_links_alternate_names(self):
        banana = self.comparison_purchase("Market A", "בננה", "8", "012345678905")
        uncoded = self.comparison_purchase("Market B", "בָנָנָה", "7")
        self.comparison_purchase("Market C", "בננה", "6", "2000000000008")
        large = self.comparison_purchase("Market D", "בננה ענק", "5")
        self.comparison_purchase("Market A", "בננה", "2", unit="piece")
        self.comparison_purchase("Market B", "בננה", "3", unit=None)

        match, = self.client.get("/api/products?compare=1").json
        self.assertEqual((match["id"], match["store_count"], match["purchases"]), (banana, 3, 5))
        self.assertEqual(len(self.client.get("/api/products").json), 2)
        report_url = f"/api/products/{banana}/prices?summary=1"
        report = self.client.get(report_url).json
        self.assertEqual({
            (row["merchant"], row["quantity_unit"]): row["effective_rate"] for row in report["stores"]
        }, {("Market A", "kg"): 800, ("Market B", "kg"): 700, ("Market C", "kg"): 600,
            ("Market A", "piece"): 200, ("Market B", None): 300})
        self.assertEqual(self.client.get(f"/api/products/{uncoded}/prices?summary=1").json, report)
        self.assertEqual(len(self.client.get(f"/api/products/{uncoded}/prices").json), 1)

        large_report = self.client.get(f"/api/products/{large}/prices?summary=1").json
        link_endpoint = "/api/product-links"
        link_data = {"keys": [large_report["product"]["key"], report["product"]["key"]]}
        self.assertEqual(self.client.post(link_endpoint, json=link_data).status_code, 403)
        for name in (None, "Unrelated name"):
            result = self.client.post(link_endpoint, json={**link_data, "name": name}, headers=self.headers)
            self.assertEqual((result.status_code, result.json["error"]), (422, "invalid_product_link_name"))
        link_data["name"] = large_report["product"]["name"]
        for _ in range(2):
            self.assertEqual(self.client.post(link_endpoint, json=link_data,
                                              headers=self.headers).status_code, 204)
        storage.initialize(self.database)
        self.comparison_purchase("Market D", "בננה ענק", "4", "LOCAL2", day=2)
        group, = self.client.get("/api/products?compare=1").json
        self.assertEqual((group["id"], group["name"], group["store_count"], group["purchases"]),
                         (banana, "בננה ענק", 4, 7))
        for query in ("בננה ענק", "LOCAL2", "00012345678905"):
            self.assertEqual(self.client.get("/api/products", query_string={"q": query}).json, [group])
        merged = self.client.get(report_url).json
        self.assertEqual(merged["product"]["name"], "בננה ענק")
        self.assertIn("בננה ענק", merged["product"]["names"])
        self.assertEqual(merged["product"]["store_count"], 4)
        link, = merged["product"]["links"]
        self.assertEqual(next(row["effective_rate"] for row in merged["stores"]
                              if row["merchant"] == "Market D"), 400)
        self.assertEqual(self.client.delete(f"/api/product-links/{link['id']}", headers=self.headers).status_code, 204)
        self.assertEqual(self.client.get(report_url).json, report)

    def test_comparison_keeps_conflicting_global_barcodes_separate_until_linked(self):
        first = self.comparison_purchase("Market A", "Milk 3%", "5", "012345678905", unit="piece")
        second = self.comparison_purchase("Market B", "Milk 3%", "6", "012345678912", unit="piece")
        self.comparison_purchase("Market C", "Milk 3%", "7", unit="piece")
        self.comparison_purchase("Market D", "Milk 1%", "4", unit="piece")
        self.assertEqual(self.client.get("/api/products?compare=1").json, [])
        report_url = f"/api/products/{first}/prices?summary=1"
        self.assertEqual([row["merchant"] for row in self.client.get(report_url).json["stores"]], ["Market A"])
        link_endpoint = "/api/product-links"
        first_key = self.client.get(report_url).json["product"]["key"]
        second_key = self.client.get(f"/api/products/{second}/prices?summary=1").json["product"]["key"]
        self.assertEqual(self.client.post(link_endpoint, json={"keys": [first_key, first_key]},
                                          headers=self.headers).status_code, 422)
        self.assertEqual(self.client.post(link_endpoint, json={"keys": [first_key, "name:missing"], "name": "Milk 3%"},
                                          headers=self.headers).status_code, 404)
        self.assertEqual(self.client.post(link_endpoint, json={"keys": [first_key, second_key], "name": "Milk 3%"},
                                          headers=self.headers).status_code, 204)
        self.assertEqual({row["merchant"] for row in self.client.get(report_url).json["stores"]},
                         {"Market A", "Market B", "Market C"})

    def test_comparison_lists_products_with_prices_in_different_units(self):
        apples = self.comparison_purchase("Market A", "Apples", "5", unit="kg")
        self.comparison_purchase("Market B", "Apples", "2", unit="piece")
        self.comparison_purchase("Market C", "Apples", "6", unit=None)
        product, = self.client.get("/api/products?compare=1").json
        self.assertEqual((product["id"], product["store_count"]), (apples, 3))
        report = self.client.get(f"/api/products/{apples}/prices?summary=1").json
        self.assertEqual({row["quantity_unit"] for row in report["stores"]}, {"kg", "piece", None})

    def test_comparison_reuses_link_between_names_when_a_barcode_appears(self):
        regular = self.comparison_purchase("Market A", "בננה", "7")
        large = self.comparison_purchase("Market B", "בננה ענק", "6")

        def report(product_id):
            return self.client.get(f"/api/products/{product_id}/prices?summary=1").json

        response = self.client.post("/api/product-links", headers=self.headers,
                                    json={"keys": [report(regular)["product"]["key"], report(large)["product"]["key"]],
                                          "name": "בננה"})
        self.assertEqual(response.status_code, 204)
        barcoded = self.comparison_purchase("Market C", "בננה ענק", "5", "012345678905")
        self.assertEqual({row["merchant"] for row in report(barcoded)["stores"]},
                         {"Market A", "Market B", "Market C"})
        self.assertEqual(len(report(barcoded)["product"]["links"]), 1)
        self.assertEqual(report(barcoded)["product"]["name"], "בננה")
        other = self.comparison_purchase("Market D", "בננה", "4", "012345678912")
        self.assertEqual({row["merchant"] for row in report(regular)["stores"]}, {"Market A", "Market B"})
        self.assertEqual([row["merchant"] for row in report(barcoded)["stores"]], ["Market C"])
        self.assertEqual([row["merchant"] for row in report(other)["stores"]], ["Market D"])

    def test_linking_a_third_product_can_use_an_existing_alternate_name(self):
        regular = self.comparison_purchase("Market A", "בננה", "7", "012345678905")
        large = self.comparison_purchase("Market B", "בננה ענק", "6")
        ripe = self.comparison_purchase("Market C", "בננה בשלה", "5")

        def product(product_id):
            return self.client.get(f"/api/products/{product_id}/prices?summary=1").json["product"]

        first = self.client.post("/api/product-links", headers=self.headers, json={
            "keys": [product(regular)["key"], product(large)["key"]], "name": "בננה",
        })
        self.assertEqual(first.status_code, 204)
        first_link, = product(regular)["links"]
        second = self.client.post("/api/product-links", headers=self.headers, json={
            "keys": [product(regular)["key"], product(ripe)["key"]], "name": "בננה ענק",
        })
        self.assertEqual(second.status_code, 204)
        self.assertEqual(product(ripe)["name"], "בננה ענק")
        self.assertEqual(set(product(regular)["names"]), {"בננה", "בננה ענק", "בננה בשלה"})
        group, = self.client.get("/api/products?compare=1").json
        self.assertEqual((group["name"], group["store_count"]), ("בננה ענק", 3))

        undone = self.client.delete(f"/api/product-links/{first_link['id']}", headers=self.headers)
        self.assertEqual(undone.status_code, 204)
        self.assertEqual(product(regular)["name"], "בננה")
        self.assertEqual(product(large)["name"], "בננה ענק")

    def comparison_purchase(self, merchant, name, price, barcode=None, unit="kg", day=1):
        draft = {"merchant": merchant, "date": f"2026-05-{day:02}", "total": price,
                 "items": [{"name": name, "barcode": barcode, "quantity": "1",
                            "quantity_unit": unit, "amount": price}]}
        saved = self.save(draft)
        self.assertEqual(saved.status_code, 201, saved.json)
        return storage.detail(self.database, saved.json["id"])["items"][0]["product_id"]

    def test_product_link_suggestions_review_dismiss_and_keep_variants_separate(self):
        banana = self.comparison_purchase("Market A", "בָנָנָה", "7", "012345678905")
        large = self.comparison_purchase("Market B", "בננה ענק", "6")
        self.comparison_purchase("Market C", "בננהירוקה", "5")
        self.comparison_purchase("Market A", "Milk 1 L", "4", unit="piece")
        self.comparison_purchase("Market B", "Milk 1 L 2 pack", "8", unit="piece")
        endpoint = "/api/product-link-suggestions"
        pair, = self.client.get(endpoint).json
        self.assertEqual({product["id"] for product in pair}, {banana, large})
        report = self.client.get(f"/api/products/{banana}/prices?summary=1").json
        self.assertEqual(report["product"]["store_count"], 1)

        keys = [product["key"] for product in pair]
        self.assertEqual(self.client.post(endpoint + "/dismiss", json={"keys": keys}).status_code, 403)
        response = self.client.post(endpoint + "/dismiss", json={"keys": keys[::-1]}, headers=self.headers)
        self.assertEqual(response.status_code, 204)
        self.assertEqual(self.client.get(endpoint).json, [])
        storage.initialize(self.database)
        self.assertEqual(self.client.get(endpoint).json, [])

        response = self.client.post("/api/product-links", json={"keys": keys, "name": "בננה ענק"}, headers=self.headers)
        self.assertEqual(response.status_code, 204)
        merged = self.client.get(f"/api/products/{banana}/prices?summary=1").json
        self.assertEqual(merged["product"]["store_count"], 2)
        self.assertEqual(self.client.get(endpoint).json, [])

    def test_digital_receipt_imports_extract_and_require_confirmation_for_matches(self):
        provider = Mock()
        provider.extract_pdf.side_effect = lambda _data: self.draft()
        provider.extract_text.side_effect = lambda _text: self.draft()
        self.app.config["OCR_PROVIDER"] = lambda: provider
        pdf = io.BytesIO()
        with Image.new("RGB", (100, 100), "white") as page:
            page.save(pdf, "PDF")
        payload = pdf.getvalue()

        def upload(data, filename):
            return self.client.post("/api/import-receipt", data={"receipt": (io.BytesIO(data), filename)},
                                    headers=self.headers)

        imported = upload(payload, "receipt.pdf")
        self.assertEqual(imported.status_code, 200, imported.json)
        provider.extract_pdf.assert_called_with(payload)
        self.assertEqual(imported.json["items"][0]["category"], "dairy")
        ordinary = self.save(self.draft())
        first = self.save(imported.json)
        self.assertEqual(first.status_code, 409)
        saved = self.save({**imported.json, "confirmedImportMatches": [ordinary.json["id"]]})
        self.assertEqual(saved.status_code, 201)
        attached = EmailMessage()
        attached["Subject"] = "Receipt attached"
        attached.set_content("Your receipt is attached.")
        attached.add_attachment(payload, maintype="application", subtype="pdf", filename="invoice.pdf")
        mailed = upload(attached.as_bytes(), "message.eml")
        self.assertEqual(mailed.json["importFingerprint"], imported.json["importFingerprint"])
        self.assertEqual(self.save({**mailed.json, "merchant": "OCR variation"}).status_code, 409)
        attached.add_attachment(payload, maintype="application", subtype="pdf", filename="invoice2.pdf")
        self.assertEqual(upload(attached.as_bytes(), "message.eml").json["error"], "import_multiple_attachments")

        email = EmailMessage()
        email["Subject"] = "Receipt"
        email.set_content("<style>Ignored</style><p>Milk ₪6.90</p><img src='https://example.org/tracker'>", subtype="html")
        self.assertEqual(upload(email.as_bytes(), "receipt.eml").status_code, 200)
        self.assertEqual(provider.extract_text.call_args.args[0].strip(), "Milk ₪6.90")
        pasted = self.client.post("/api/import-receipt", data={"email_text": "Milk ₪6.90"}, headers=self.headers)
        self.assertEqual(pasted.status_code, 200)
        self.assertEqual(pasted.json["importFingerprint"], upload(email.as_bytes(), "receipt.eml").json["importFingerprint"])
        self.assertEqual(upload(b"bad file", "receipt.pdf").json["error"], "invalid_pdf_import")

    def test_price_alerts_respect_frequency_threshold_direction_and_read_state(self):
        settings = "/api/price-alerts/settings"
        url = "/api/price-alerts"

        def buy(day, price, merchant="Market A", unit="piece"):
            receipt = {"merchant": merchant, "date": f"2026-05-{day:02}", "total": price,
                       "items": [{"name": "Milk", "quantity": "1", "quantity_unit": unit, "amount": price}]}
            return self.save(receipt).json["id"]

        self.assertEqual(self.client.post(settings, headers=self.headers,
                                        json={"increases": True, "decreases": False, "threshold": 10,
                                              "min_purchases": 3}).status_code, 200)
        buy(1, "10")
        buy(2, "12")
        buy(3, "12.50")
        buy(3, "42", merchant="Market B")
        buy(3, "20", unit="kg")
        self.assertEqual(self.client.get(url).json["unread"], 0)
        increase = buy(4, "15")
        buy(5, "10")
        alerts = self.client.get(url).json
        self.assertEqual((alerts["unread"], len(alerts["alerts"])), (1, 1))
        alert, = alerts["alerts"]
        self.assertEqual((alert["receipt_id"], alert["previous_rate"], alert["current_rate"]), (increase, 1250, 1500))
        self.assertEqual(self.client.post("/api/price-alerts/read", headers=self.headers).status_code, 204)
        self.assertEqual(self.client.get(url).json["unread"], 0)
        self.client.post(settings, headers=self.headers, json={**alerts["settings"], "decreases": True})
        decrease = buy(6, "9")
        self.assertEqual(self.client.get(url).json["alerts"][0]["receipt_id"], decrease)
        self.assertEqual(self.client.delete(f"/api/receipts/{decrease}", headers=self.headers).status_code, 204)
        self.assertEqual(len(self.client.get(url).json["alerts"]), 1)

    @patch.dict("os.environ", {"MISTRAL_API_KEY": "test-key", "GEMINI_API_KEY": "test-key"})
    @patch("shekel.ocr._post_json")
    def test_digital_import_adapters_use_provider_document_and_text_input(self, post):
        annotation = json.dumps(HEBREW_ANNOTATION)
        mistral = ocr.MistralReceiptProvider()
        post.return_value = {"document_annotation": annotation}
        payload = b"%PDF-1.4"
        self.assertEqual(mistral.extract_pdf(payload)["merchant"], HEBREW_ANNOTATION["merchant"])
        document = post.call_args.args[1]["document"]
        self.assertEqual(base64.b64decode(document["document_url"].split(",", 1)[1]), payload)
        post.return_value = {"choices": [{"message": {"content": annotation}}]}
        self.assertEqual(mistral.extract_text("Receipt body")["total"], HEBREW_ANNOTATION["total"])
        self.assertEqual(post.call_args.args[1]["messages"][-1], {"role": "user", "content": "Receipt body"})
        self.assertTrue(post.call_args.args[0].endswith("/chat/completions"))

        gemini = ocr.GeminiReceiptProvider("gemini-4-neon")
        post.return_value = {"status": "completed", "steps": [
            {"type": "model_output", "content": [{"type": "text", "text": annotation}]},
        ]}
        self.assertEqual(gemini.extract_text("Receipt body")["total"], HEBREW_ANNOTATION["total"])
        self.assertEqual(post.call_args.args[1]["input"], "Receipt body")
        self.assertFalse(post.call_args.args[1]["store"])
        self.assertEqual(gemini.extract_pdf(payload)["total"], HEBREW_ANNOTATION["total"])
        self.assertEqual(post.call_args.args[1]["input"][0]["mime_type"], "application/pdf")

    def test_overview_comparison_and_monthly_budget_thresholds(self):
        url = "/api/budgets?month=2026-05"
        response = self.client.post(url, headers=self.headers, json={"overall": "17", "dairy": "6.90"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual({row["status"] for row in response.json}, {"on_track"})
        self.assertEqual(self.save(self.draft()).status_code, 201)
        self.assertEqual(self.save({**self.draft(), "date": "2026-03-19", "total": "7.00",
                                    "merchant": "Market B"}).status_code, 201)
        result = self.client.get("/api/journal?month=2026-05&compare=2026-03").json
        overall, dairy = result["budgets"]
        self.assertEqual((overall["spent"], overall["status"]), (1490, "approaching"))
        self.assertEqual((dairy["spent"], dairy["status"]), (690, "reached"))
        comparison = result["comparison"]
        self.assertEqual((comparison["previous_total"], comparison["previous_trips"]), (700, 1))
        self.assertEqual({row["label"]: row["change"] for row in comparison["stores"]},
                         {"שופרסל דיל": 1490, "Market B": -700})
        self.assertEqual(next(row["change"] for row in comparison["categories"] if row["label"] == "dairy"), 0)
        self.assertEqual([(row["month"], row["trips"]) for row in result["trend"]][-3:],
                         [("2026-03", 1), ("2026-04", 0), ("2026-05", 1)])
        self.assertEqual(self.client.get("/api/budgets?month=2026-03").json, [])
        invalid = self.client.post(url, headers=self.headers, json={"overall": "0", "dairy": None})
        self.assertEqual(invalid.status_code, 422)
        self.assertEqual(len(self.client.get(url).json), 2)
        updated = self.client.post(url, headers=self.headers, json={"overall": "12", "dairy": None}).json
        self.assertEqual([(row["category"], row["status"], row["remaining"]) for row in updated],
                         [("overall", "exceeded", -290)])

    def test_spending_trend_ranges_and_all_saved_months(self):
        endpoint = "/api/spending-trend?month=2026-05"
        self.assertEqual(self.client.get(endpoint + "&range=all").json, [])
        for date in ("2015-01-01", "2026-05-01", "2026-07-01"):
            self.assertEqual(self.save({**self.draft(), "date": date}).status_code, 201)
        for value, length, start in (("6m", 6, "2025-12"), ("1y", 12, "2025-06"),
                                     ("2y", 24, "2024-06"), ("5y", 60, "2021-06")):
            with self.subTest(range=value):
                trend = self.client.get(f"{endpoint}&range={value}").json
                self.assertEqual((len(trend), trend[0]["month"], trend[-1]["month"]), (length, start, "2026-05"))
                self.assertEqual(trend[-2], {"month": "2026-04", "total": 0, "trips": 0})
        history = self.client.get(endpoint + "&range=all").json
        self.assertEqual([row["month"] for row in history], ["2015-01", "2026-05", "2026-07"])
        self.assertEqual(self.client.get(endpoint + "&range=forever").status_code, 400)
        overview = self.client.get("/api/journal?month=2026-05&compare=2026-04&range=1y").json
        self.assertEqual(len(overview["trend"]), 12)
        self.assertEqual((overview["total"], overview["comparison"]["previous_total"]), (1490, 0))

    def test_store_purchase_history_groups_receipts_and_orders_by_purchase_date(self):
        def purchase(merchant, date, name, time=None):
            response = self.save({
                "merchant": merchant, "date": date, "total": "4.50",
                "items": [{"name": name, "quantity": "1", "amount": "4.50"}],
                "metadata": {"purchase_time": time} if time else {},
            })
            self.assertEqual(response.status_code, 201, response.json)
            return response.json["id"]

        latest = purchase("Market & Deli", "2026-06-10", "Bread", "18:15")
        morning = purchase("market & deli", "2026-06-10", "Milk", "08:30")
        purchase("Other market", "2026-06-11", "Apples")
        oldest = purchase("Market & Deli", "2026-05-02", "Rice")
        path = "/api/store-purchases"
        query = {"merchant": "market deli"}

        history = self.client.get(path, query_string=query).json
        self.assertEqual([row["id"] for row in history], [latest, morning, oldest])
        self.assertEqual([row["items"][0]["name"] for row in history], ["Bread", "Milk", "Rice"])
        self.assertEqual(history[0]["purchase_time"], "18:15")
        self.assertEqual(history[0]["items"][0]["amount"], 450)
        self.assertEqual(self.client.get(path, query_string={"merchant": "unknown"}).json, [])

        self.assertEqual(self.client.delete(f"/api/receipts/{morning}", headers=self.headers).status_code, 204)
        refreshed = self.client.get(path, query_string=query).json
        self.assertEqual([row["id"] for row in refreshed], [latest, oldest])

    def test_six_categories_suggest_specific_products_and_appear_in_reports(self):
        cases = {
            "produce": ("ירקות קפואים", "ברוקולי קפוא", "Frozen peas", "כרוב לבן", "סלק טרי",
                        "חציל חממה", "בטטה", "קישואים במשקל", "גמבה אדומה", "עגבניות"),
            "dairy": ("חלב שוקולד", "Eggs"),
            "protein": ("Frozen salmon", "Frozen chicken", "דג סלמון קפוא"),
            "snacks": ("גלידת וניל", "עוגיות אוראו", "קרקרים מלוחים", "Dark chocolate"),
            "household": ("סבון נקה", "משחת שיניים", "Shampoo", "סבון כלים", "ג'ל כביסה",
                          "Fabric softener", "כוסות חד-פעמיות", "שקיות מזון", "Baking paper",
                          'תמ"ל מטרנה', "חטיף לכלב", "Cat food", "נייר טואלט"),
            "pantry": ("Frozen chicken schnitzel", "Frozen pizza", "חומוס יבש", "חומוס מוכן",
                       "טחינה גולמית", "סלט טונה", "זיתים ירוקים", "Pastrami", "סלט כרוב",
                       "לחם חיטה", "מיץ תפוזים", "Unrecognized item"),
        }
        for category, names in cases.items():
            for name in names:
                with self.subTest(name=name):
                    self.assertEqual(storage.categorize(name), category)

        draft = {**self.draft(), "total": "7.01", "discount": "0.00", "requestId": "a" * 32,
                 "items": [{"name": names[0], "quantity": "1", "amount": "1.00"}
                           for names in cases.values()]}
        draft["items"].append({"name": "Manual choice", "quantity": "1", "amount": "1.00", "category": "deli"})
        response = self.save(draft)
        self.assertEqual(response.status_code, 201, response.json)
        self.assertEqual(self.save(draft).json["id"], response.json["id"])
        journal = self.client.get("/api/journal?month=2026-05&compare=2026-04").json
        self.assertEqual({row["category"]: row["total"] for row in journal["categories"]},
                         {**dict.fromkeys(cases, 100), "pantry": 200, "adjustment": 1})
        self.assertEqual(journal["total"], 701)
        self.assertIn({"category": "deli", "name": None, "total": 100}, journal["category_breakdown"]["pantry"])

    def test_category_migration_reclassifies_saved_items_and_combines_budgets_once(self):
        barcode = "012345678905"
        for day, name, code in [
            (22, "Frozen peas", None), (23, "Frozen salmon", barcode), (24, "Ice cream", None),
            (25, "Frozen pizza", None), (26, "Freezer mystery", None), (27, "Hand soap", None),
            (21, "Frozen peas", barcode), (28, "Unidentified", None), (29, "Milk", None),
        ]:
            saved = self.save({"merchant": "Market", "date": f"2026-05-{day:02}",
                               "total": "2.01", "discount": "0.25",
                               "items": [{"name": name, "barcode": code, "category": "dairy",
                                          "quantity": "1", "amount": "2.50", "discount": "0.25"}]})
            self.assertEqual(saved.status_code, 201, saved.json)

        with storage.connect(self.database) as db:
            db.execute("ALTER TABLE items DROP COLUMN original_category")
            db.execute("PRAGMA user_version=1")
            db.execute("UPDATE items SET category='frozen' WHERE id <= 5 OR id=7")
            db.execute("UPDATE items SET category='personal_care' WHERE id=6")
            db.execute("UPDATE items SET category='custom' WHERE id=8")
            db.execute("UPDATE products SET category='frozen'")
            db.executemany("INSERT INTO budgets VALUES('2026-05',?,?)", [
                ("overall", 20000), ("pantry", 500), ("bakery", 400), ("frozen", 300),
                ("personal_care", 200), ("cleaning", 100),
            ])

        for _ in range(2):
            storage.initialize(self.database)
            journal = self.client.get("/api/journal?month=2026-05&compare=2026-04").json
            self.assertEqual(journal["total"], 1809)
            self.assertEqual(sum(row["total"] for row in journal["categories"]), 1809)
            self.assertEqual(journal["category_breakdown"]["produce"],
                             [{"category": "frozen", "name": None, "total": 450}])
            self.assertEqual({row["category"]: row["amount"] for row in journal["budgets"]},
                             {"overall": 20000, "pantry": 1200, "household": 300})
            with storage.connect(self.database) as db:
                self.assertEqual([tuple(row) for row in db.execute(
                    "SELECT category,original_category FROM items ORDER BY id"
                )], [
                    ("produce", "frozen"), ("protein", "frozen"), ("snacks", "frozen"),
                    ("pantry", "frozen"), ("pantry", "frozen"), ("household", "personal_care"),
                    ("produce", "frozen"), ("pantry", "custom"), ("dairy", None),
                ])
                self.assertEqual(db.execute(
                    "SELECT p.category FROM products AS p JOIN items AS i ON i.product_id=p.id WHERE i.id=7"
                ).fetchone()[0], "protein")
                self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(), [])

    def test_editing_a_regrouped_item_preserves_its_breakdown(self):
        draft = {"merchant": "Market", "date": "2026-05-21", "total": "2.00",
                 "items": [{"name": "Frozen peas", "quantity": "1", "amount": "2.00", "category": "frozen"}]}
        receipt_id = self.save(draft).json["id"]
        path = f"/api/receipts/{receipt_id}"
        before, = self.client.get(path).json["items"]
        draft["items"][0].update(category="produce", amount="3.00")
        response = self.client.put(path, json={**draft, "total": "3.00"}, headers=self.headers)
        self.assertEqual(response.status_code, 200, response.json)
        after, = self.client.get(path).json["items"]
        self.assertEqual((after["id"], after["category"], after["original_category"], after["amount"]),
                         (before["id"], "produce", "frozen", 300))

    def test_scan_endpoint_preprocesses_before_provider(self):
        class Provider:
            def extract(self, processed):
                with Image.open(io.BytesIO(processed)) as image:
                    assert (image.format, image.mode) == ("JPEG", "L")
                return ocr._draft_from_annotation(HEBREW_ANNOTATION)

        self.app.config["OCR_PROVIDER"] = Provider
        response = self.client.post("/api/scan", data={"receipt": (io.BytesIO(photo()), "receipt.png")},
                                    headers=self.headers)
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(response.json["items"][0]["category"], "dairy")
        self.assertEqual(self.client.get("/api/journal?month=2026-05").json["total"], 0)

    def test_scan_warns_for_a_previously_saved_receipt_and_rechecks_on_save(self):
        draft = self.draft()
        draft["metadata"] = {"purchase_time": "09:15"}
        existing = self.save(draft).json["id"]
        with patch.object(ocr, "scan", return_value=self.draft() | {"metadata": {"purchase_time": "10:15"}}):
            different_purchase = self.scan()
        self.assertNotIn("duplicateMatches", different_purchase.json)
        with patch.object(ocr, "scan", return_value=draft.copy()):
            scanned = self.scan()
        self.assertEqual(scanned.status_code, 200)
        self.assertEqual([match["id"] for match in scanned.json["duplicateMatches"]], [existing])
        self.assertEqual(len(self.client.get("/api/receipts").json), 1)
        self.assertEqual(self.save(scanned.json).status_code, 409)
        saved = self.save({**scanned.json, "confirmedImportMatches": [existing]})
        self.assertEqual(saved.status_code, 201)

    def test_scan_matches_the_original_photo_even_when_new_ocr_is_partial(self):
        with patch.object(ocr, "scan", return_value=self.draft()):
            initial = self.scan()
        saved = self.save(initial.json)
        self.assertEqual(saved.status_code, 201)
        with patch.object(ocr, "scan", return_value={"date": "", "merchant": "", "items": []}):
            partial = self.scan()
        self.assertEqual(partial.status_code, 200)
        self.assertEqual([match["id"] for match in partial.json["duplicateMatches"]], [saved.json["id"]])

    def scan(self):
        return self.client.post("/api/scan", data={"receipt": (io.BytesIO(photo()), "receipt.png")},
                                headers=self.headers)

    @patch.dict("os.environ", {"MISTRAL_API_KEY": "test-key"})
    @patch("shekel.ocr.requests.post")
    def test_mistral_scan_sends_jpeg_and_reads_structured_annotation(self, post):
        post.return_value = Mock(status_code=200)
        post.return_value.json.return_value = {"document_annotation": json.dumps(HEBREW_ANNOTATION)}
        response = self.scan()
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(response.json["items"][1]["name"], "מלפפון")
        post.assert_called_once()
        (url,), options = post.call_args
        self.assertEqual(url, "https://api.mistral.ai/v1/ocr")
        self.assertEqual(options["headers"], {"Authorization": "Bearer test-key"})
        self.assertFalse(options["allow_redirects"])
        payload = options["json"]
        self.assertEqual(payload["model"], "mistral-ocr-4-1")
        image = payload["document"]["image_url"]
        self.assertEqual(payload["document"]["type"], "image_url")
        self.assertTrue(image.startswith("data:image/jpeg;base64,"))
        with Image.open(io.BytesIO(base64.b64decode(image.split(",", 1)[1]))) as processed:
            self.assertEqual((processed.format, processed.mode), ("JPEG", "L"))
        output_format = payload["document_annotation_format"]
        self.assertEqual(output_format["type"], "json_schema")
        self.assertIn("items", output_format["json_schema"]["schema"]["required"])
        self.assertIn("metadata", output_format["json_schema"]["schema"]["required"])
        item_schema = output_format["json_schema"]["schema"]["properties"]["items"]["items"]
        self.assertEqual(item_schema["properties"]["category"]["enum"], list(storage.CATEGORY_NAMES))

    @patch.dict("os.environ", {"GEMINI_API_KEY": "google-secret", "MISTRAL_API_KEY": "mistral-secret"})
    @patch("shekel.ocr.requests.post")
    def test_scan_models_are_listed_and_google_selection_routes_to_gemini(self, post):
        model_list = self.client.get("/api/scan/models")
        self.assertEqual(model_list.json["default"], "mistral-ocr-4-1")
        self.assertEqual({model["id"] for model in model_list.json["models"]},
                         {"mistral-ocr-4-1", "gemini-4-neon", "gemini-4-hydrogen"})
        self.assertTrue(all(model["configured"] for model in model_list.json["models"]))
        self.assertNotIn("secret", model_list.get_data(as_text=True))

        def respond(_url, **options):
            schema = options["json"]["response_format"]["schema"]
            if schema == ocr.TRANSCRIPTION_SCHEMA:
                annotation = {"items": [{"name": "חלב 3%", "line_amount": "6.90"}, {"name": "פאק צ'וי"}]}
            else:
                items = [
                    {field: value for field, value in item.items() if value is not None}
                    for item in HEBREW_ANNOTATION["items"]
                ]
                items[0]["category"] = "other"
                items[1].update(name="פאק צ'וי", category="produce")
                annotation = {**HEBREW_ANNOTATION, "items": items}
            response = Mock(status_code=200)
            response.json.return_value = {
                "status": "completed",
                "steps": [
                    {"type": "thought", "content": [{"type": "text", "text": "Ignore this step."}]},
                    {"type": "model_output", "content": [{"type": "text", "text": json.dumps(annotation)}]},
                ],
            }
            return response

        post.side_effect = respond
        for model in ("gemini-4-neon", "gemini-4-hydrogen"):
            with self.subTest(model=model):
                post.reset_mock()
                response = self.client.post("/api/scan", data={
                    "model": model, "receipt": (io.BytesIO(photo()), "receipt.png"),
                }, headers=self.headers)
                self.assertEqual(response.status_code, 200, response.json)
                self.assertEqual(response.json["items"][0]["barcode"], "012345678905")
                self.assertEqual(response.json["items"][1]["name"], "פאק צ'וי")
                self.assertEqual(response.json["items"][1]["unit_price"], "4.50")
                self.assertEqual(storage.categorize("פאק צ'וי"), "produce")
                self.assertEqual([item["category"] for item in response.json["items"]], ["dairy", "produce"])
                scans = post.call_args_list
                schemas = [call.kwargs["json"]["response_format"]["schema"] for call in scans]
                if model == "gemini-4-neon":
                    self.assertEqual(schemas, [ocr.GEMINI_RECEIPT_SCHEMA])
                else:
                    self.assertCountEqual(schemas, [ocr.GEMINI_RECEIPT_SCHEMA, ocr.TRANSCRIPTION_SCHEMA])
                    self.assertEqual(ocr.TRANSCRIPTION_SCHEMA["properties"]["items"]["items"]["required"], ["name"])
                (url,), options = next(call for call in scans if call.kwargs["json"]["response_format"]["schema"] == ocr.GEMINI_RECEIPT_SCHEMA)
                self.assertEqual(url, "https://generativelanguage.googleapis.com/v1beta/interactions")
                self.assertEqual(options["headers"]["x-goog-api-key"], "google-secret")
                self.assertEqual(options["headers"]["Api-Revision"], "2026-05-20")
                self.assertFalse(options["allow_redirects"])
                connect_timeout, read_timeout = options["timeout"]
                self.assertEqual(connect_timeout, 5)
                self.assertAlmostEqual(read_timeout, 85)
                payload = options["json"]
                self.assertEqual(payload["model"], model)
                expected_prompt = ocr.NEON_RECEIPT_PROMPT if model == "gemini-4-neon" else ocr.GEMINI_RECEIPT_PROMPT
                self.assertEqual(payload["system_instruction"], expected_prompt)
                self.assertFalse(payload["store"])
                self.assertEqual(payload["generation_config"], {"thinking_level": "low"})
                self.assertEqual(payload["response_format"]["mime_type"], "application/json")
                self.assertIn("items", payload["response_format"]["schema"]["required"])
                item_schema = payload["response_format"]["schema"]["properties"]["items"]["items"]
                self.assertEqual(item_schema["required"], ["name", "category"])
                self.assertEqual(item_schema["properties"]["category"]["enum"], list(storage.CATEGORY_NAMES))
                self.assertEqual(payload["input"][0]["mime_type"], "image/jpeg")
                self.assertEqual(payload["input"][0]["resolution"], "high")
                with Image.open(io.BytesIO(base64.b64decode(payload["input"][0]["data"]))) as prepared:
                    self.assertEqual((prepared.mode, prepared.size), ("RGB", (450, 630)))

        self.assertEqual(self.save(response.json).status_code, 201)
        item, = self.client.get("/api/products?q=פאק").json
        self.assertEqual(item["category"], "produce")

    def test_literal_rows_remove_inventions_and_preserve_printed_hebrew(self):
        draft = ocr._draft_from_annotation({
            "merchant": "Test", "total": "33.70",
            "items": [
                {"name": "יוגרט תנובא 3%", "gross_amount": "19.90"},
                {"name": "אוראו וניל", "gross_amount": "6.90"},
                {"name": "אוראו וניל", "gross_amount": "6.90"},
                {"name": "אוראו וניל", "gross_amount": "6.90"},
                {"name": "ביצים טריות", "gross_amount": "19.90"},
            ],
        })
        rows = ocr._transcribed_items({"items": [
            {"name": "יוגורט תנובה 3%", "line_amount": "19.90"},
            {"name": "אוראו וניל", "line_amount": "6.90"},
            {"name": "אוראו וניל", "line_amount": "6.90"},
        ]})
        verified = ocr._ground_items(draft, rows)
        self.assertEqual([item["name"] for item in verified["items"]],
                         ["יוגורט תנובה 3%", "אוראו וניל", "אוראו וניל"])
        self.assertEqual(verified["total"], "33.70")
        self.assertTrue(verified["unverified_items"])

    def test_unmatched_or_ambiguous_transcription_does_not_insert_a_row(self):
        draft = ocr._draft_from_annotation({
            "merchant": "Test", "total": "14.00",
            "items": [{"name": "חלב תנובה 1%", "gross_amount": "14.00"},
                      {"name": "חלב תנובה 5%", "gross_amount": "14.00"}],
        })
        rows = ocr._transcribed_items({"items": [{"name": "חלב תנובה 3%", "line_amount": "14.00"}]})
        verified = ocr._ground_items(draft, rows)
        self.assertEqual(verified["items"], [])
        self.assertTrue(verified["unverified_items"])

    def test_mistral_uses_complete_ocr_text_to_ground_annotated_names(self):
        lines = ["# חנות בדיקה", "יוגורט תנובה 10.00", "סה״כ לתשלום 10.00"]
        result = {
            "document_annotation": json.dumps({
                "merchant": "Test", "total": "10.00",
                "items": [{"name": "יוגרט תנובה", "gross_amount": "10.00"},
                          {"name": "חטיף", "gross_amount": "5.00"}],
            }),
            "pages": [{"markdown": "\n".join(lines)}],
        }
        draft = ocr._draft_from_result(result)
        self.assertEqual([item["name"] for item in draft["items"]], ["יוגורט תנובה"])
        self.assertTrue(draft["unverified_items"])

    @patch.dict("os.environ", {"GEMINI_API_KEY": "test-key"})
    @patch("shekel.ocr.monotonic", side_effect=[100, 160, 185])
    @patch("shekel.ocr.requests.post")
    def test_gemini_detail_retry_shares_scan_time_budget(self, post, _clock):
        post.return_value = Mock(status_code=200)
        post.return_value.json.return_value = {"status": "completed", "steps": []}
        provider = ocr.GeminiReceiptProvider("gemini-4-neon")
        page = Image.new("L", (100, 150), 255)
        with self.assertRaisesRegex(ocr.ScanError, "receipt_unreadable"):
            provider.extract(b"jpeg")
        with self.assertRaisesRegex(ocr.ScanError, "receipt_unreadable"):
            provider.extract_pages([page])
        self.assertEqual([call.kwargs["timeout"] for call in post.call_args_list], [(5, 85), (5, 25)])
        self.assertTrue(all(call.kwargs["json"]["system_instruction"] == ocr.NEON_RECEIPT_PROMPT
                            for call in post.call_args_list))
        with self.assertRaisesRegex(ocr.ScanUnavailable, "provider_timeout"):
            provider.extract_pages([page])
        self.assertEqual(post.call_count, 2)

    @patch.dict("os.environ", {"GEMINI_API_KEY": "test-key"})
    @patch("shekel.ocr.requests.post")
    def test_gemini_verification_timeout_leaves_a_reviewable_draft(self, post):
        structured = Mock(status_code=200)
        structured.json.return_value = {
            "status": "completed",
            "steps": [{"type": "model_output", "content": [{"type": "text", "text": json.dumps(HEBREW_ANNOTATION)}]}],
        }

        def respond(_url, **options):
            if options["json"]["response_format"]["schema"] == ocr.TRANSCRIPTION_SCHEMA:
                raise requests.Timeout()
            return structured

        post.side_effect = respond
        draft = ocr.GeminiReceiptProvider("gemini-4-hydrogen").extract(b"jpeg")
        self.assertTrue(draft["verification_unavailable"])
        self.assertEqual([item["name"] for item in draft["items"]], ["חלב 3%", "מלפפון"])

    @patch.dict("os.environ", {"GEMINI_API_KEY": ""})
    @patch("shekel.ocr.requests.post")
    def test_unknown_or_unconfigured_scan_model_does_not_upload_photo(self, post):
        for model, status, error in [
            ("unknown", 400, "invalid_scan_model"),
            ("gemini-4-neon", 503, "gemini_unconfigured"),
        ]:
            with self.subTest(model=model):
                response = self.client.post("/api/scan", data={
                    "model": model, "receipt": (io.BytesIO(photo()), "receipt.png"),
                }, headers=self.headers)
                self.assertEqual((response.status_code, response.json), (status, {"error": error}))
        post.assert_not_called()

    @patch.dict("os.environ", {"MISTRAL_API_KEY": "test-key"})
    @patch("shekel.ocr.requests.post")
    def test_mistral_service_errors_are_actionable(self, post):
        for status, code in [(401, "provider_access"), (403, "provider_access"), (402, "provider_credits"),
                             (429, "provider_rate_limit"), (503, "provider_error"), (504, "provider_timeout")]:
            with self.subTest(status=status):
                post.return_value = Mock(status_code=status)
                response = self.scan()
                self.assertEqual((response.status_code, response.json), (503, {"error": code}))
        for failure, code in [(requests.Timeout, "provider_timeout"), (requests.ConnectionError, "provider_error")]:
            with self.subTest(failure=failure):
                post.side_effect = failure("private upstream details")
                response = self.scan()
                self.assertEqual((response.status_code, response.json), (503, {"error": code}))

    @patch.dict("os.environ", {"MISTRAL_API_KEY": "test-key"})
    @patch("shekel.ocr.requests.post")
    def test_mistral_handles_malformed_and_empty_annotations(self, post):
        post.return_value = Mock(status_code=200)
        for annotation, status, code in [
            ("invalid JSON", 503, "provider_error"),
            ('{"items":[null]}', 503, "provider_error"),
            (None, 422, "receipt_unreadable"),
            ('{"items":[]}', 422, "receipt_unreadable"),
        ]:
            with self.subTest(annotation=annotation):
                post.return_value.json.return_value = {"document_annotation": annotation}
                response = self.scan()
                self.assertEqual((response.status_code, response.json), (status, {"error": code}))

    @patch.dict("os.environ", {"MISTRAL_API_KEY": "test-key"})
    @patch("shekel.ocr.requests.post")
    def test_mistral_recovers_receipt_rows_when_annotation_is_missing_or_partial(self, post):
        post.return_value = Mock(status_code=200)
        markdown = """# שופרסל דיל
תאריך 21/05/2026 9:05
| 6.90 | חלב 3% |
| מלפפון | 2 x 4.50 | 9.00 |
הנחת מוצר 1.00-
הנחה לכל הקבלה 0.50-
סה״כ הנחות 1.50-
סה״כ לתשלום **14.40**
אשראי 14.40
"""
        for annotation, merchant in [(None, "שופרסל דיל"),
                                     ('{"merchant":"שופרסל","items":[]}', "שופרסל")]:
            with self.subTest(annotation=annotation):
                post.return_value.json.return_value = {
                    "document_annotation": annotation, "pages": [{"markdown": markdown}],
                }
                response = self.scan()
                self.assertEqual(response.status_code, 200, response.json)
                draft = response.json
                self.assertTrue(draft["scan_partial"])
                self.assertEqual((draft["merchant"], draft["date"], draft["total"], draft["discount"]),
                                 (merchant, "2026-05-21", "14.40", "0.50"))
                self.assertEqual([(item["name"], item["quantity"], item["amount"]) for item in draft["items"]],
                                 [("חלב 3%", "", "6.90"), ("מלפפון", "2", "9.00")])
                self.assertEqual(draft["metadata"], {
                    "purchase_time": "09:05", "discount_total": "1.50",
                    "payments": [{"method": "credit_card", "amount": "14.40"}],
                })
                self.assertEqual(self.client.get("/api/journal?month=2026-05").json["receipts"], [])

    def test_markdown_fallback_recovers_visual_order_hebrew(self):
        draft = ocr._draft_from_result({"pages": [{"markdown": """# הקידב רפוס
18/12/2026
בלח 6.90
ןופפלמ 9.00
מולשתל כ"הס 15.90
"""}]})
        self.assertEqual((draft["merchant"], draft["total"]), ("סופר בדיקה", "15.90"))
        self.assertEqual([item["name"] for item in draft["items"]], ["חלב", "מלפפון"])

    def test_markdown_fallback_recovers_printed_price_per_kilogram(self):
        draft = ocr._draft_from_result({"pages": [{"markdown": 'עגבניות 0.750 ק״ג × 20.00 15.00\nסה״כ לתשלום 15.00'}]})
        item, = draft["items"]
        self.assertEqual((item["quantity"], item["quantity_unit"], item["unit_price"], item["amount"]),
                         ("0.75", "kg", "20.00", "15.00"))

    def test_markdown_fallback_only_keeps_barcode_labeled_on_item_row(self):
        draft = ocr._draft_from_result({"pages": [{"markdown": (
            "מלפפון ברקוד 012345678905 | 2 x 4.50 | 9.00\n"
            "חלב 6.90\nסה״כ לתשלום 15.90\nברקוד 000234567890\n"
        )}]})
        self.assertEqual([(item["name"], item["barcode"]) for item in draft["items"]],
                         [("מלפפון", "012345678905"), ("חלב", None)])

    @patch.dict("os.environ", {"MISTRAL_API_KEY": "test-key"})
    @patch("shekel.ocr.requests.post")
    def test_unreadable_long_receipt_retries_as_detail_pages(self, post):
        image = Image.new("L", (1800, 3200), 240)
        draw = ImageDraw.Draw(image)
        draw.rectangle((670, 20, 1130, 3180), fill=255)
        font = ImageFont.load_default(size=24)
        for row in range(100, 3100, 70):
            draw.text((700, row), "Cucumber 2 x 4.50 9.00", font=font, fill=35)
        buffer = io.BytesIO()
        image.save(buffer, "PNG")

        pages = ocr._detail_pages(buffer.getvalue())
        self.assertGreaterEqual(len(pages), 2)
        self.assertLess(max(page.width for page in pages), 700)
        first = Mock(status_code=200)
        first.json.return_value = {"document_annotation": None}
        second = Mock(status_code=200)
        second.json.return_value = {"document_annotation": json.dumps(HEBREW_ANNOTATION)}
        post.side_effect = [first, second]
        response = self.client.post("/api/scan", data={"receipt": (io.BytesIO(buffer.getvalue()), "receipt.png")},
                                    headers=self.headers)
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(response.json["total"], "14.90")
        self.assertEqual(post.call_count, 2)
        document = post.call_args.kwargs["json"]["document"]
        self.assertEqual(document["type"], "document_url")
        self.assertTrue(document["document_url"].startswith("data:application/pdf;base64,"))
        pdf = base64.b64decode(document["document_url"].split(",", 1)[1])
        self.assertEqual(pdf.count(b"/Type /Page\n"), len(pages))

    def test_invalid_inputs_and_unconfigured_scanning(self):
        self.assertEqual(self.save({"merchant": []}).status_code, 422)
        self.assertEqual(self.client.get("/api/journal?month=2026-00").status_code, 400)
        with self.assertRaisesRegex(ocr.ScanError, "image_format"):
            ocr.preprocess(b"not an image")
        with patch.dict("os.environ", {"MISTRAL_API_KEY": ""}):
            response = self.scan()
        self.assertEqual((response.status_code, response.json["error"]), (503, "scan_unconfigured"))

    @patch.dict("os.environ", {"SHEKEL_REQUIRE_AUTH": "1", "SHEKEL_PASSWORD": ""})
    def test_app_opens_without_password_and_checks_request_header(self):
        app = create_app({"TESTING": True, "DATABASE": self.database})
        client = app.test_client()
        self.assertEqual(client.get("/healthz").status_code, 200)
        response = client.get("/")
        self.assertEqual((response.status_code, response.headers["Cache-Control"]), (200, "no-store"))
        response.close()
        self.assertEqual(client.post("/api/receipts", json=self.draft()).status_code, 403)

    def test_preferences_are_shared_and_partial_updates_preserve_other_choices(self):
        laptop = create_app({"TESTING": True, "DATABASE": self.database}).test_client()
        endpoint = "/api/settings"
        expected = {"language": "en", "theme": "light", "scan_model": "mistral-ocr-4-1"}
        self.assertEqual(laptop.get(endpoint).json, expected)
        expected.update(language="he", scan_model="gemini-4-neon")
        response = self.client.post(endpoint, json={"language": "he", "scan_model": "gemini-4-neon"}, headers=self.headers)
        self.assertEqual((response.status_code, response.json), (200, expected))
        self.assertEqual(laptop.get(endpoint).json, expected)

        expected["theme"] = "dark"
        self.assertEqual(laptop.post(endpoint, json={"theme": "dark"}, headers=self.headers).json, expected)
        self.assertEqual(self.client.post(endpoint, json={"language": "xx", "theme": "light"}, headers=self.headers).status_code, 422)
        self.assertEqual(self.client.get(endpoint).json, expected)

    def test_backup_contains_committed_data_and_cannot_overwrite(self):
        self.assertEqual(self.save(self.draft()).status_code, 201)
        destination = self.database.parent / "backup.sqlite3"
        storage.backup(self.database, destination)
        with storage.connect(destination) as db:
            self.assertEqual(db.execute("SELECT total FROM receipts").fetchone()[0], 1490)
        with self.assertRaises(FileExistsError):
            storage.backup(self.database, destination)


if __name__ == "__main__":
    unittest.main()
