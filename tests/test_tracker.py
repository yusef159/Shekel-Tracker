import base64
import io
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image, ImageDraw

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


HEBREW_TEXT = """שופרסל דיל
תאריך 21/05/2026
חלב 3% 6.90
מלפפון 2 x 4.50 9.00
הנחה 1.00-
סה״כ לתשלום 14.90
"""


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.tempdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tempdir.cleanup)
        self.database = Path(self.tempdir.name) / "tracker.sqlite3"
        self.app = create_app({"TESTING": True, "DATABASE": self.database})
        self.client = self.app.test_client()
        self.headers = {"X-Shekel-Request": "1"}

    def draft(self):
        return ocr.adapt({"content": HEBREW_TEXT})

    def save(self, draft):
        return self.client.post("/api/receipts", json=draft, headers=self.headers)

    def test_hebrew_fixture_validates_saves_and_aggregates(self):
        draft = self.draft()
        self.assertEqual((draft["merchant"], draft["date"], draft["total"]), ("שופרסל דיל", "2026-05-21", "14.90"))
        self.assertEqual([item["quantity"] for item in draft["items"]], [1, "2"])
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
        self.assertEqual((price["amount"], price["quantity"]), (900, "2"))
        details = self.client.get(f"/api/receipts/{saved.json['id']}").json
        self.assertEqual(details["items"][0]["name"], "חלב 3%")

    def test_structured_receipt_uses_currency_and_item_discount(self):
        def field(value):
            return {"valueCurrency": {"amount": value}}

        result = {"content": "הנחה 2.00-", "documents": [{"fields": {
            "MerchantName": {"valueString": "מחסני השוק"},
            "TransactionDate": {"valueDate": "2026-05-21"},
            "Total": field(10),
            "Items": {"valueArray": [{"valueObject": {
                "Description": {"valueString": "יוגורט"}, "Quantity": {"valueNumber": 2},
                "Price": field(6), "TotalPrice": field(10), "DiscountAmount": field(2)
            }}]}
        }}]}
        draft = ocr.adapt(result)
        self.assertEqual(draft["discount"], "0.00")
        self.assertEqual(draft["items"][0]["amount"], "12.00")
        self.assertEqual(self.save(draft).status_code, 201)

    def test_mismatch_is_transactional_and_requires_confirmation(self):
        draft = self.draft()
        draft["total"] = "15.40"
        response = self.save(draft)
        self.assertEqual(response.json["error"], "total_mismatch")
        self.assertEqual(self.client.get("/api/journal?month=2026-05").json["receipts"], [])
        draft["acceptAdjustment"] = True
        self.assertEqual(self.save(draft).status_code, 201)
        journal = self.client.get("/api/journal?month=2026-05").json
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

    def test_scan_endpoint_preprocesses_before_provider(self):
        class Provider:
            def extract(self, processed):
                with Image.open(io.BytesIO(processed)) as image:
                    assert (image.format, image.mode) == ("JPEG", "L")
                return ocr.adapt({"content": HEBREW_TEXT})

        self.app.config["OCR_PROVIDER"] = Provider
        response = self.client.post("/api/scan", data={"receipt": (io.BytesIO(photo()), "receipt.png")},
                                    headers=self.headers)
        self.assertEqual(response.status_code, 200, response.json)
        self.assertEqual(response.json["items"][0]["category"], "dairy")
        self.assertEqual(self.client.get("/api/journal?month=2026-05").json["total"], 0)

    def test_prebuilt_read_fallback(self):
        with patch.dict("os.environ", {"AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT": "https://example.invalid",
                                       "AZURE_DOCUMENT_INTELLIGENCE_KEY": "test-key"}):
            provider = ocr.AzureReceiptProvider()
        with patch.object(provider, "analyze", side_effect=[{"content": ""}, {"content": HEBREW_TEXT}]) as analyze:
            self.assertEqual(len(provider.extract(b"mock-image")["items"]), 2)
            self.assertEqual(analyze.call_args.kwargs["model"], "prebuilt-read")

    def test_invalid_inputs_and_unconfigured_scanning(self):
        self.assertEqual(self.save({"merchant": []}).status_code, 422)
        self.assertEqual(self.client.get("/api/journal?month=2026-00").status_code, 400)
        with self.assertRaisesRegex(ocr.ScanError, "image_format"):
            ocr.preprocess(b"not an image")
        with patch.dict("os.environ", {"AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT": "", "AZURE_DOCUMENT_INTELLIGENCE_KEY": ""}):
            response = self.client.post("/api/scan", data={"receipt": (io.BytesIO(photo()), "receipt.png")},
                                        headers=self.headers)
        self.assertEqual((response.status_code, response.json["error"]), (503, "scan_unconfigured"))

    def test_auth_and_request_header(self):
        self.app.config.update(PASSWORD="test-long-password", USERNAME="test")
        self.assertEqual(self.client.get("/").status_code, 401)
        self.assertEqual(self.client.get("/healthz").status_code, 200)
        auth = base64.b64encode(b"test:test-long-password").decode()
        response = self.client.get("/", headers={"Authorization": "Basic " + auth})
        self.assertEqual((response.status_code, response.headers["Cache-Control"]), (200, "no-store"))
        response.close()
        self.assertEqual(self.client.post("/api/receipts", json=self.draft(),
                                         headers={"Authorization": "Basic " + auth}).status_code, 403)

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
