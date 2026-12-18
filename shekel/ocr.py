"""Preprocess receipt photos and adapt OCR provider results to an editable draft."""

import io
import os
import re
import time
from datetime import date
from decimal import Decimal, InvalidOperation
from urllib.parse import urlsplit

import cv2
import numpy as np
import requests
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()
Image.MAX_IMAGE_PIXELS = 26_000_000


class ScanError(Exception):
    pass


class ScanUnavailable(ScanError):
    pass


def _page_crop(image):
    height, width = image.shape
    scale = min(1, 800 / max(height, width))
    preview = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    edges = cv2.Canny(cv2.GaussianBlur(preview, (5, 5), 0), 45, 130)
    edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    for contour in sorted(contours, key=cv2.contourArea, reverse=True)[:12]:
        area = cv2.contourArea(contour) / preview.size
        if area < 0.27:
            break
        polygon = cv2.approxPolyDP(contour, 0.025 * cv2.arcLength(contour, True), True)
        if len(polygon) != 4 or not cv2.isContourConvex(polygon):
            continue
        points = polygon.reshape(4, 2).astype(np.float32) / scale
        center = points.mean(axis=0)
        angles = np.arctan2(points[:, 1] - center[1], points[:, 0] - center[0])
        points = points[np.argsort(angles)]
        points = np.roll(points, -int(np.argmin(points.sum(axis=1))), axis=0)
        a, b, c, d = points
        wide = int(max(np.linalg.norm(b - a), np.linalg.norm(c - d)))
        tall = int(max(np.linalg.norm(d - a), np.linalg.norm(c - b)))
        if min(wide, tall) < 100:
            continue
        corners = np.float32([[0, 0], [wide - 1, 0], [wide - 1, tall - 1], [0, tall - 1]])
        matrix = cv2.getPerspectiveTransform(points, corners)
        return cv2.warpPerspective(image, matrix, (wide, tall), borderValue=255)
    return image


def _deskew(image):
    height, width = image.shape
    scale = min(1, 850 / max(height, width))
    small = cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    edges = cv2.Canny(small, 70, 160)
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 35, minLineLength=30, maxLineGap=12)
    if lines is None:
        return image
    angles = [np.degrees(np.arctan2(y2 - y1, x2 - x1)) for x1, y1, x2, y2 in lines[:, 0]]
    angles = [(angle + 90) % 180 - 90 for angle in angles]
    horizontal = [angle for angle in angles if abs(angle) < 16]
    vertical = [angle for angle in angles if abs(angle) > 74]
    if len(vertical) > 2 * max(3, len(horizontal)):
        image = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
        horizontal = [(angle + 180) % 180 - 90 for angle in vertical]
    if len(horizontal) < 4 or abs(angle := float(np.median(horizontal))) < 0.6:
        return image
    height, width = image.shape
    rotation = cv2.getRotationMatrix2D((width / 2, height / 2), angle, 1)
    new_width = int(height * abs(rotation[0, 1]) + width * abs(rotation[0, 0]))
    new_height = int(height * abs(rotation[0, 0]) + width * abs(rotation[0, 1]))
    rotation[0, 2] += (new_width - width) / 2
    rotation[1, 2] += (new_height - height) / 2
    return cv2.warpAffine(image, rotation, (new_width, new_height), borderValue=255)


def preprocess(payload):
    try:
        with Image.open(io.BytesIO(payload), formats=["JPEG", "PNG", "WEBP", "HEIF"]) as source:
            if source.width * source.height > Image.MAX_IMAGE_PIXELS:
                raise ScanError("image_size")
            source = ImageOps.exif_transpose(source)
            source.thumbnail((2500, 2500))
            gray = np.asarray(source.convert("L"))
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        raise ScanError("image_format") from error
    if min(gray.shape) < 64:
        raise ScanError("image_size")
    cropped = _page_crop(gray)
    background = cv2.GaussianBlur(cv2.dilate(cropped, np.ones((17, 17), np.uint8)), (0, 0), 9)
    flattened = cv2.divide(cropped, np.maximum(background, 1), scale=255)
    denoised = cv2.medianBlur(flattened, 3)
    contrasted = cv2.createCLAHE(clipLimit=2, tileGridSize=(8, 8)).apply(denoised)
    rotated = _deskew(contrasted)
    ok, encoded = cv2.imencode(".jpg", cv2.copyMakeBorder(rotated, 12, 12, 12, 12, cv2.BORDER_CONSTANT, value=255),
                               [cv2.IMWRITE_JPEG_QUALITY, 92])
    if not ok:
        raise ScanError("image_format")
    return encoded.tobytes()


class AzureReceiptProvider:
    """The provider contract is extract(JPEG bytes) -> editable receipt draft."""
    api_version = "2024-11-30"

    def __init__(self):
        self.endpoint = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT", "").strip().rstrip("/")
        self.key = os.getenv("AZURE_DOCUMENT_INTELLIGENCE_KEY", "")
        if not self.endpoint or not self.key:
            raise ScanUnavailable("scan_unconfigured")
        parsed = urlsplit(self.endpoint)
        if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.path or parsed.query or parsed.fragment:
            raise ScanUnavailable("scan_unconfigured")

    def extract(self, image):
        draft = adapt(self.analyze(image))
        if not draft["items"]:
            try:
                read = adapt(self.analyze(image, model="prebuilt-read"))
            except ScanError:
                return draft
            for key in ("merchant", "date", "total"):
                if draft[key] in ("", None):
                    draft[key] = read[key]
            draft["items"] = read["items"]
            if draft["discount"] == "0.00":
                draft["discount"] = read["discount"]
        return draft

    def analyze(self, image, model="prebuilt-receipt"):
        base = f"{self.endpoint}/documentintelligence/documentModels/{model}/analyze"
        headers = {"Ocp-Apim-Subscription-Key": self.key}
        deadline = time.monotonic() + 32
        try:
            with requests.Session() as session:
                response = session.post(base, params={"api-version": self.api_version, "stringIndexType": "unicodeCodePoint"},
                                        headers={**headers, "Content-Type": "application/octet-stream"},
                                        data=image, timeout=10, allow_redirects=False)
                if response.status_code != 202:
                    raise ScanError("provider_error")
                operation = response.headers.get("Operation-Location", "")
                expected, actual = urlsplit(self.endpoint), urlsplit(operation)
                if (actual.scheme, actual.netloc) != (expected.scheme, expected.netloc):
                    raise ScanError("provider_error")
                while time.monotonic() < deadline:
                    time.sleep(1)
                    response = session.get(operation, headers=headers, timeout=6, allow_redirects=False)
                    if response.status_code == 429:
                        continue
                    if response.status_code != 200:
                        raise ScanError("provider_error")
                    result = response.json()
                    if result.get("status") == "succeeded":
                        return result.get("analyzeResult", {})
                    if result.get("status") in {"failed", "canceled"}:
                        raise ScanError("provider_error")
        except (requests.RequestException, ValueError) as error:
            raise ScanError("provider_error") from error
        raise ScanError("provider_timeout")


def _money(raw):
    if raw is None:
        return None
    try:
        value = Decimal(str(raw).replace(",", "."))
        if value.is_finite():
            return format(value.quantize(Decimal("0.01")), "f")
    except InvalidOperation:
        pass
    return None


def _field(fields, key):
    field = fields.get(key) or {}
    if "valueCurrency" in field:
        return _money(field["valueCurrency"].get("amount"))
    if "valueNumber" in field:
        return field["valueNumber"]
    return field.get("valueString") or field.get("valueDate") or field.get("content")


AMOUNT = re.compile(r"(?<![\d.,])(?:-\s*)?\d+[.,]\d{2}(?:\s*-)?(?![\d.,:/])")
TOTAL = re.compile(r"סה[״\"׳'\s]*כ|לתשלום|\btotal\b", re.I)
NON_ITEM = re.compile(
    r"(?:מע[״\"׳']?מ|מסוף|תאריך|שעה|עודף|מזומן|אשראי|חשבונית|קבלה|סניף|טלפון|תשלום|tax|cash|change|visa|subtotal|receipt)",
    re.I,
)
DISCOUNT = re.compile(r"הנח[הת]|מבצע|\bdiscount\b", re.I)
NUMERIC_DATE = re.compile(r"(?<!\d)(\d{1,4})[./-](\d{1,2})[./-](\d{2,4})(?!\d)")
QUANTITY = re.compile(r"(?<!\d)(\d+(?:[.,]\d{1,3})?)\s*[x×*]\s*\d+[.,]\d{2}", re.I)
DIRECTION_MARKS = str.maketrans("", "", "\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")


def _date(text):
    match = NUMERIC_DATE.search(str(text or ""))
    if match:
        first, second, third = match.groups()
        year, month, day = (first, second, third) if len(first) == 4 else (third, second, first)
        year = 2000 + int(year) if len(year) == 2 else int(year)
        try:
            return date(year, int(month), int(day)).isoformat()
        except ValueError:
            pass
    return ""


def _text_draft(content):
    lines = [line.translate(DIRECTION_MARKS).strip() for line in content.splitlines() if line.strip()]
    draft = {"merchant": "", "date": "", "total": None, "discount": "0.00", "items": []}
    highest = -1
    for line in lines:
        if not draft["date"]:
            draft["date"] = _date(line)
        amounts = list(AMOUNT.finditer(line))
        if not amounts or NUMERIC_DATE.search(line):
            if not draft["merchant"] and re.search(r"[א-תA-Za-z]{2}", line) and not NON_ITEM.search(line):
                draft["merchant"] = line[:160]
            continue
        at_start = not line[:amounts[0].start()].strip(" ₪")
        match = amounts[0] if at_start else amounts[-1]
        token = match.group().replace(" ", "")
        amount = _money("-" + token[:-1] if token.endswith("-") else token)
        if amount is None:
            continue
        label = AMOUNT.sub(" ", line).strip(" ₪|:*-")
        if TOTAL.search(label) and not NON_ITEM.search(label.replace("לתשלום", "")):
            rank = 2 if "לתשלום" in label else 1
            if rank >= highest:
                draft["total"], highest = amount, rank
            continue
        if DISCOUNT.search(label) and (Decimal(amount) < 0 or label.startswith(("הנח", "discount"))):
            draft["discount"] = _money(Decimal(draft["discount"]) + abs(Decimal(amount)))
            continue
        if NON_ITEM.search(label) or not re.search(r"[א-תA-Za-z]{2}", label) or Decimal(amount) < 0:
            continue
        quantity = QUANTITY.search(line)
        name = AMOUNT.sub(" ", QUANTITY.sub(" ", line)).strip(" ₪|:*-")
        draft["items"].append({"name": " ".join(name.split())[:160],
                               "quantity": quantity[1].replace(",", ".") if quantity else 1,
                               "amount": amount, "discount": "0.00"})
    return draft


def _field_money(fields, key):
    raw = _field(fields, key)
    if (amount := _money(raw)) is not None:
        return amount
    match = AMOUNT.search(str(raw or ""))
    if match:
        token = match.group().replace(" ", "")
        return _money("-" + token[:-1] if token.endswith("-") else token)
    return None


def adapt(result):
    text = result.get("content", "")
    draft = _text_draft(text)
    documents = result.get("documents") or []
    if not documents:
        return draft
    fields = documents[0].get("fields", {})
    draft["merchant"] = _field(fields, "MerchantName") or draft["merchant"]
    draft["date"] = _date(_field(fields, "TransactionDate")) or draft["date"]
    total = _field_money(fields, "Total")
    if total is not None:
        draft["total"] = total
    structured = []
    negative_discounts = Decimal(0)
    explicit_item_discounts = Decimal(0)
    for item in (fields.get("Items") or {}).get("valueArray", []):
        values = item.get("valueObject", {})
        name = _field(values, "Description") or _field(values, "Name")
        amount = _field_money(values, "TotalPrice")
        quantity = _field(values, "Quantity") or 1
        unit_price = _field_money(values, "Price")
        discount = _field_money(values, "DiscountAmount") or _field_money(values, "Discount") or "0.00"
        if not name:
            continue
        if amount is None and unit_price is not None:
            try:
                amount = _money(Decimal(unit_price) * Decimal(str(quantity)))
            except InvalidOperation:
                pass
        if DISCOUNT.search(str(name)) and amount and Decimal(amount) < 0:
            negative_discounts += abs(Decimal(amount))
            continue
        discount = abs(Decimal(discount))
        if amount is not None and discount and unit_price is not None:
            try:
                gross = Decimal(unit_price) * Decimal(str(quantity))
                if _money(gross - discount) == amount:
                    amount = _money(gross)
            except InvalidOperation:
                pass
        explicit_item_discounts += discount
        structured.append({"name": str(name)[:160], "quantity": quantity, "amount": amount, "discount": _money(discount)})
    if structured:
        draft["items"] = structured
        printed = Decimal(draft["discount"])
        # The text and structured outputs may represent the same discount lines.
        draft["discount"] = _money(max(Decimal(0), printed - explicit_item_discounts, negative_discounts))
    return draft


def scan(payload, provider_factory=AzureReceiptProvider):
    provider = provider_factory()
    return provider.extract(preprocess(payload))
