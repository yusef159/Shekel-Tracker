import base64
import io
import json
import sqlite3
import tempfile
import unittest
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
        with sqlite3.connect(legacy_path) as db:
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
        draft["items"][0]["category"] = "other"
        self.assertEqual(self.save(draft).status_code, 201)
        draft["items"][0]["name"] = "חָלָב   3%"
        del draft["items"][0]["category"]
        self.assertEqual(self.save(draft).status_code, 201)
        item, = self.client.get("/api/products?q=חלב").json
        self.assertEqual((item["category"], item["purchases"]), ("other", 2))

    def test_new_categories_suggest_specific_products_and_appear_in_reports(self):
        cases = {
            "frozen": ("ירקות קפואים", "גלידת וניל", "Frozen chicken schnitzel"),
            "snacks": ("עוגיות אוראו", "קרקרים מלוחים", "Dark chocolate"),
            "personal_care": ("סבון נקה", "משחת שיניים", "Shampoo"),
            "cleaning": ("סבון כלים", "ג'ל כביסה", "Fabric softener"),
            "disposables": ("כוסות חד-פעמיות", "שקיות מזון", "Baking paper"),
            "deli": ("חומוס מוכן", "טחינה גולמית", "סלט טונה", "זיתים ירוקים", "Pastrami"),
            "baby_pets": ('תמ"ל מטרנה', "חטיף לכלב", "Cat food"),
        }
        for category, names in cases.items():
            for name in names:
                with self.subTest(name=name):
                    self.assertEqual(storage.categorize(name), category)
        for name, category in (("חומוס יבש", "pantry"), ("חלב שוקולד", "dairy"),
                               ("נייר טואלט", "household"), ("עגבניות", "produce"),
                               ("כרוב לבן", "produce"), ("סלק טרי", "produce"),
                               ("חציל חממה", "produce"), ("בטטה", "produce"),
                               ("קישואים במשקל", "produce"), ("גמבה אדומה", "produce"),
                               ("ברוקולי קפוא", "frozen"), ("סלט כרוב", "deli")):
            with self.subTest(name=name):
                self.assertEqual(storage.categorize(name), category)

        draft = {**self.draft(), "total": str(len(cases) + 1), "discount": "0.00",
                 "items": [{"name": names[0], "quantity": "1", "amount": "1.00"} for names in cases.values()]}
        draft["items"].append({"name": "Manual choice", "quantity": "1", "amount": "1.00", "category": "deli"})
        response = self.save(draft)
        self.assertEqual(response.status_code, 201, response.json)
        journal = self.client.get("/api/journal?month=2026-05").json
        self.assertEqual({row["category"]: row["total"] for row in journal["categories"]},
                         {**dict.fromkeys(cases, 100), "deli": 200})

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
                self.assertEqual(storage.categorize("פאק צ'וי"), "other")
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
        with sqlite3.connect(destination) as db:
            self.assertEqual(db.execute("SELECT total FROM receipts").fetchone()[0], 1490)
        with self.assertRaises(FileExistsError):
            storage.backup(self.database, destination)


if __name__ == "__main__":
    unittest.main()
