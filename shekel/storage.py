import hashlib
import json
import re
import sqlite3
import unicodedata
from contextlib import contextmanager
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


CATEGORIES = {
    "produce": r"ירק|פירות|עגבני|מלפפון|תפוח|בננ|אבוקדו|בצל|גזר|פלפל|חסה|לימון|תות|תפוז|apple|banana|tomato|onion|carrot|cucumber|lettuce|berries|pepper|avocado",
    "dairy": r"חלב|יוגורט|גבינ|קוטג|ביצי|חמאה|שמנת|milk|yogurt|cheese|cottage|eggs|butter|cream",
    "bakery": r"לחם|פית[הו]|חל[הו]|לחמני|בייגל|מאפה|bread|pita|bagel|rolls|croissant",
    "protein": r"עוף|בקר|טונה|סלמון|בשר|שניצל|פסטרמה|דג|chicken|beef|tuna|salmon|meat|fish",
    "pantry": r"אורז|קמח|פסטה|שמן|שיבולת|טחינ|סוכר|מלח|קפה|תה ירוק|קטניות|rice|flour|pasta|olive oil|oats|tahini|sugar|coffee|beans",
    "drinks": r"מיץ|מים מינרל|משקה|סודה|יין|בירה|juice|sparkling water|soda|wine|beer",
    "household": r"ניקוי|סבון|נייר טואלט|שקיות אשפה|כביסה|soap|detergent|toilet paper|cleaner|trash bags",
}
CATEGORY_NAMES = tuple(CATEGORIES) + ("other",)


class ValidationError(Exception):
    pass


def normalize(name):
    name = "".join(char for char in unicodedata.normalize("NFKC", name).casefold()
                   if unicodedata.category(char) not in {"Mn", "Cf"})
    return " ".join(re.sub(r"[^\w]+", " ", name).split())


def categorize(name):
    name = normalize(name)
    return next((category for category, pattern in CATEGORIES.items() if re.search(pattern, name)), "other")


SCHEMA = """
CREATE TABLE IF NOT EXISTS receipts (
    id INTEGER PRIMARY KEY,
    merchant TEXT NOT NULL,
    merchant_key TEXT NOT NULL,
    purchased_on TEXT NOT NULL,
    total INTEGER NOT NULL,
    discount INTEGER NOT NULL,
    adjustment INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    name_key TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    receipt_id INTEGER NOT NULL REFERENCES receipts(id),
    product_id INTEGER NOT NULL REFERENCES products(id),
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity TEXT NOT NULL,
    amount INTEGER NOT NULL,
    discount INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS save_requests (
    request_id TEXT PRIMARY KEY,
    fingerprint TEXT NOT NULL,
    receipt_id INTEGER NOT NULL REFERENCES receipts(id)
);
CREATE INDEX IF NOT EXISTS receipts_date ON receipts(purchased_on);
CREATE INDEX IF NOT EXISTS items_receipt ON items(receipt_id);
CREATE INDEX IF NOT EXISTS items_product ON items(product_id);
"""


@contextmanager
def connect(path):
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    try:
        with db:
            yield db
    finally:
        db.close()


def initialize(path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with connect(path) as db:
        db.execute("PRAGMA journal_mode = WAL")
        db.executescript(SCHEMA)


def _decimal(value, places, maximum, error):
    if isinstance(value, bool):
        raise ValidationError(error)
    try:
        number = Decimal(str(value))
        if not number.is_finite() or number < 0 or number > maximum or number != round(number, places):
            raise ValidationError(error)
        return number
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValidationError(error) from exc


def _cents(value):
    return int(_decimal(value, 2, 10_000_000, "invalid_money") * 100)


def _name(raw, error):
    if not isinstance(raw, str) or len(raw.strip()) > 160 or not normalize(raw):
        raise ValidationError(error)
    return " ".join(raw.split())


def save(path, draft):
    if not isinstance(draft, dict):
        raise ValidationError("invalid_receipt")
    request_id = draft.get("requestId")
    if request_id is not None and (not isinstance(request_id, str) or not re.fullmatch(r"[a-f0-9]{32}", request_id)):
        raise ValidationError("invalid_receipt")
    merchant = _name(draft.get("merchant"), "invalid_merchant")
    try:
        purchased_on = date.fromisoformat(draft.get("date")).isoformat()
    except (ValueError, TypeError) as exc:
        raise ValidationError("invalid_date") from exc
    total = _cents(draft.get("total"))
    discount = _cents(draft.get("discount", 0))
    raw_items = draft.get("items")
    if not isinstance(raw_items, list) or not 1 <= len(raw_items) <= 300:
        raise ValidationError("invalid_items")
    items = []
    for raw in raw_items:
        if not isinstance(raw, dict):
            raise ValidationError("invalid_items")
        name = _name(raw.get("name"), "invalid_name")
        quantity = _decimal(raw.get("quantity"), 3, 100_000, "invalid_quantity")
        if quantity <= 0:
            raise ValidationError("invalid_quantity")
        amount = _cents(raw.get("amount"))
        line_discount = _cents(raw.get("discount", 0))
        if line_discount > amount:
            raise ValidationError("invalid_discount")
        chosen_category = raw.get("category")
        category = chosen_category if chosen_category in CATEGORY_NAMES else None
        items.append((name, category, str(quantity), amount, line_discount))
    subtotal = sum(item[3] - item[4] for item in items)
    if discount > subtotal:
        raise ValidationError("invalid_discount")
    adjustment = total - (subtotal - discount)
    if adjustment and draft.get("acceptAdjustment") is not True:
        raise ValidationError("total_mismatch")

    with connect(path) as db:
        if request_id:
            fingerprint = hashlib.sha256(json.dumps([merchant, purchased_on, total, discount, items]).encode()).hexdigest()
            db.execute("BEGIN IMMEDIATE")
            existing = db.execute("SELECT fingerprint,receipt_id FROM save_requests WHERE request_id=?",
                                  (request_id,)).fetchone()
            if existing:
                if existing["fingerprint"] != fingerprint:
                    raise ValidationError("receipt_already_saved")
                return existing["receipt_id"]
        receipt = db.execute(
            "INSERT INTO receipts(merchant,merchant_key,purchased_on,total,discount,adjustment) VALUES(?,?,?,?,?,?)",
            (merchant, normalize(merchant), purchased_on, total, discount, adjustment),
        ).lastrowid
        for name, category, quantity, amount, line_discount in items:
            key = normalize(name)
            product = db.execute("SELECT id,category FROM products WHERE name_key=?", (key,)).fetchone()
            category = category or (product["category"] if product else categorize(name))
            if product:
                product_id = product["id"]
                db.execute("UPDATE products SET category=? WHERE id=?", (category, product_id))
            else:
                product_id = db.execute("INSERT INTO products(name,name_key,category) VALUES(?,?,?)",
                                        (name, key, category)).lastrowid
            db.execute("INSERT INTO items(receipt_id,product_id,name,category,quantity,amount,discount) VALUES(?,?,?,?,?,?,?)",
                       (receipt, product_id, name, category, quantity, amount, line_discount))
        if request_id:
            db.execute("INSERT INTO save_requests(request_id,fingerprint,receipt_id) VALUES(?,?,?)",
                       (request_id, fingerprint, receipt))
    return receipt


def detail(path, receipt_id):
    with connect(path) as db:
        receipt = db.execute("SELECT * FROM receipts WHERE id=?", (receipt_id,)).fetchone()
        if receipt is None:
            return None
        items = db.execute("SELECT * FROM items WHERE receipt_id=? ORDER BY id", (receipt_id,))
        return {**dict(receipt), "items": [dict(item) for item in items]}


def journal(path, month):
    with connect(path) as db:
        receipts = [dict(row) for row in db.execute(
            """SELECT r.*, COUNT(i.id) AS item_count FROM receipts AS r
            LEFT JOIN items AS i ON i.receipt_id=r.id WHERE r.purchased_on LIKE ?
            GROUP BY r.id ORDER BY r.purchased_on DESC,r.id DESC""", (month + "%",),
        )]
        categories = [dict(row) for row in db.execute(
            """SELECT i.category, SUM(i.amount-i.discount) AS total
            FROM items AS i JOIN receipts AS r ON r.id=i.receipt_id
            WHERE r.purchased_on LIKE ? GROUP BY i.category ORDER BY total DESC, i.category""", (month + "%",),
        )]
        stores = {}
        for receipt in receipts:
            entry = stores.setdefault(receipt["merchant_key"], {"merchant": receipt["merchant"], "total": 0, "count": 0})
            entry["total"] += receipt["total"]
            entry["count"] += 1
        for category, cents in (("discount", -sum(row["discount"] for row in receipts)),
                                ("adjustment", sum(row["adjustment"] for row in receipts))):
            if cents:
                categories.append({"category": category, "total": cents})
        return {"receipts": receipts, "categories": categories,
                "stores": sorted(stores.values(), key=lambda row: -row["total"]),
                "total": sum(row["total"] for row in receipts)}


def products(path, query):
    with connect(path) as db:
        return [dict(row) for row in db.execute(
            """SELECT p.id, p.name, p.category, COUNT(i.id) AS purchases
            FROM products AS p JOIN items AS i ON i.product_id=p.id
            WHERE instr(p.name_key, ?) > 0 GROUP BY p.id ORDER BY p.name_key LIMIT 100""", (normalize(query),),
        )]


def prices(path, product_id):
    with connect(path) as db:
        rows = db.execute(
            """SELECT r.purchased_on, r.merchant, i.quantity, i.amount, i.discount
            FROM items AS i JOIN receipts AS r ON r.id=i.receipt_id
            WHERE i.product_id=? ORDER BY r.purchased_on DESC, i.id DESC LIMIT 100""", (product_id,),
        )
        return [dict(row) for row in rows]


def backup(path, destination):
    destination = Path(destination)
    if destination.resolve() == Path(path).resolve():
        raise ValueError("Choose a different path for the backup")
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation prevents overwriting any previous backup.
    with destination.open("xb"):
        pass
    try:
        with connect(path) as source:
            target = sqlite3.connect(destination)
            try:
                source.backup(target)
                if target.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                    raise ValueError("Backup integrity check failed")
            finally:
                target.close()
    except Exception:
        destination.unlink()
        raise
