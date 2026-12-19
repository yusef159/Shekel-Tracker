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
    # Match specific product types before broad categories such as produce and household.
    "frozen": (
        r"קפוא|מוקפא|גליד[הת]|גלידות|ארטיק|קרטיב|סורבה|פיצה משפחתית|"
        r"\bfrozen\b|\bice creams?\b|\bpopsicles?\b|\bsorbet\b"
    ),
    "baby_pets": (
        r"חיתול|טיטולים|תמ ל|מטרנה|סימילאק|נוטרילון|תחליף חלב|מזון לתינוק|מגבונים לתינוק|"
        r"(?:מזון|אוכל|חטיף|חטיפים) (?:לחיות|לכלב|לחתול)|חול לחתול|"
        r"\b(?:diapers?|nappies|baby formula|infant formula|baby food|baby wipes|"
        r"(?:pet|dog|cat) (?:food|treats?)|cat litter)\b"
    ),
    "snacks": (
        r"עוגי(?:ה|ות|ית)|אוראו|קרקר|(?<!חלב )(?<!בטעם )שוקולד|חטיף|חטיפי|חטיפים|ממתק|סוכריות|"
        r"במבה|ביסלי|תפוצ יפס|צ יפס|\b(?:cookies?|oreos?|crackers?|chocolate(?! milk)|snacks?|candy|candies|chips)\b"
    ),
    "cleaning": (
        r"כביסה|מרכך (?:כביסה|בדים)|סבון כלים|נוזל כלים|מדיח|אקונומיקה|מטלית|מטליות|"
        r"(?:ניקוי|מנקה|חומר ניקוי) (?:רצפות|חלונות|אסלות|משטחים)|"
        r"\b(?:laundry|fabric softener|dish soap|dish detergent|dishwashing|dishwasher|bleach|"
        r"cleaning wipes|cleaning cloths?)\b"
    ),
    "personal_care": (
        r"סבון|שמפו|מרכך שיער|משחת שיניים|מברשת שיניים|דאודורנט|קרם (?:ידיים|גוף|פנים)|"
        r"תחליב גוף|ג ל רחצה|קצף גילוח|\b(?:soap|shampoo|hair conditioner|toothpaste|"
        r"toothbrush(?:es)?|deodorant|body wash|body lotion|hand cream|shaving foam)\b"
    ),
    "disposables": (
        r"חד פעמי|שקיות (?:מזון|אוכל|הקפאה|סנדוויץ|כריכים)|נייר (?:כסף|אפייה|אפיה|אלומיניום)|"
        r"(?:כוסות|צלחות) (?:פלסטיק|נייר)|ניילון נצמד|\b(?:disposable|food bags?|sandwich bags?|freezer bags?|"
        r"alumini?um foil|tin foil|baking paper|parchment paper|cling film|plastic wrap)\b"
    ),
    "deli": (
        r"(?<!גרגרי )(?<!גרגירי )\bחומוס\b(?! (?:יבש|משומר|גרגרים))|"
        r"טחינ|סלט|נקניק|פסטרמה|זית(?:ים|י)\b|"
        r"\b(?:hummus|houmous|tahini|salad|sausages?|salami|pastrami|olives)\b"
    ),
    "produce": (
        r"ירק|פירות|עגבני|מלפפון|תפוח|בננ|אבוקדו|בצל|גזר|פלפל|חסה|לימון|תות|תפוז|"
        r"\b(?:כרוב(?:ים|ית|יות)?|חציל(?:ים)?|בטט(?:ה|ות)|סלק|קישוא(?:ים)?|קולו?רבי|"
        r"גמב(?:ה|ות)|ברוקולי|דלע(?:ת|ות)|דלורית|לפת|צנון|צנוני(?:ת|ות)|שומר|סלרי|כרישה|אספרגוס)\b|"
        r"apple|banana|tomato|onion|carrot|cucumber|lettuce|berries|pepper|avocado"
    ),
    "dairy": r"חלב|יוגורט|גבינ|קוטג|ביצי|חמאה|שמנת|milk|yogurt|cheese|cottage|eggs|butter|cream",
    "bakery": r"לחם|פית[הו]|חל[הו]|לחמני|בייגל|מאפה|bread|pita|bagel|rolls|croissant",
    "protein": r"עוף|בקר|טונה|סלמון|בשר|שניצל|דג|chicken|beef|tuna|salmon|meat|fish",
    "pantry": r"אורז|קמח|פסטה|שמן|שיבולת|סוכר|מלח|קפה|תה ירוק|קטניות|חומוס|rice|flour|pasta|olive oil|oats|sugar|coffee|beans|chickpeas",
    "drinks": r"מיץ|מים מינרל|משקה|סודה|יין|בירה|juice|sparkling water|soda|wine|beer",
    "household": r"ניקוי|נייר טואלט|שקיות אשפה|detergent|toilet paper|cleaner|trash bags",
}
CATEGORY_NAMES = tuple(CATEGORIES) + ("other",)
RECEIPT_TEXT_FIELDS = {
    "store_address": 240, "store_phone": 48, "receipt_number": 80,
    "tax_invoice_number": 80, "cashier": 120,
}
RECEIPT_MONEY_FIELDS = ("subtotal", "tax_total", "discount_total", "amount_paid", "change")
PAYMENT_METHODS = ("cash", "credit_card", "debit_card", "card", "mobile_payment", "gift_card",
                   "voucher", "check", "bank_transfer", "other")
PURCHASE_TIME = re.compile(r"(?:[01][0-9]|2[0-3]):[0-5][0-9](?::[0-5][0-9])?")
ITEM_BARCODE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,31}")
MAX_PAYMENTS = 20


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
CREATE TABLE IF NOT EXISTS receipt_metadata (
    receipt_id INTEGER PRIMARY KEY REFERENCES receipts(id),
    data TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    receipt_id INTEGER NOT NULL REFERENCES receipts(id),
    product_id INTEGER NOT NULL REFERENCES products(id),
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity TEXT NOT NULL,
    quantity_unit TEXT,
    unit_price INTEGER,
    barcode TEXT,
    amount INTEGER NOT NULL,
    discount INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS save_requests (
    request_id TEXT PRIMARY KEY,
    fingerprint TEXT NOT NULL,
    receipt_id INTEGER NOT NULL REFERENCES receipts(id)
);
CREATE TABLE IF NOT EXISTS preferences (
    name TEXT PRIMARY KEY,
    value TEXT NOT NULL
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
        db.execute("BEGIN IMMEDIATE")
        columns = {column["name"] for column in db.execute("PRAGMA table_info(items)")}
        for name, kind in (("quantity_unit", "TEXT"), ("unit_price", "INTEGER"), ("barcode", "TEXT")):
            if name not in columns:
                db.execute(f"ALTER TABLE items ADD COLUMN {name} {kind}")


def preferences(path, changes=None):
    with connect(path) as db:
        if changes:
            db.executemany(
                "INSERT INTO preferences(name,value) VALUES(?,?) ON CONFLICT(name) DO UPDATE SET value=excluded.value",
                changes.items(),
            )
        return dict(db.execute("SELECT name,value FROM preferences"))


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


def _receipt_metadata(raw):
    if raw is None:
        return {}
    if not isinstance(raw, dict):
        raise ValidationError("invalid_receipt_details")

    metadata = {}
    for field, maximum in RECEIPT_TEXT_FIELDS.items():
        value = raw.get(field)
        if value is None:
            continue
        if not isinstance(value, str) or len(value.strip()) > maximum:
            raise ValidationError("invalid_receipt_details")
        if value := " ".join(value.split()):
            metadata[field] = value
    if (purchased_at := raw.get("purchase_time")) not in (None, ""):
        if not isinstance(purchased_at, str) or not PURCHASE_TIME.fullmatch(purchased_at):
            raise ValidationError("invalid_purchase_time")
        metadata["purchase_time"] = purchased_at
    for field in RECEIPT_MONEY_FIELDS:
        if (value := raw.get(field)) not in (None, ""):
            metadata[field] = _cents(value)

    payments = raw.get("payments", [])
    if not isinstance(payments, list) or len(payments) > MAX_PAYMENTS:
        raise ValidationError("invalid_payment")
    recorded_payments = []
    for payment in payments:
        if not isinstance(payment, dict):
            raise ValidationError("invalid_payment")
        method = payment.get("method")
        if method in (None, ""):
            method = None
        elif method not in PAYMENT_METHODS:
            raise ValidationError("invalid_payment")
        amount = payment.get("amount")
        if amount in (None, ""):
            amount = None
        if method is not None or amount is not None:
            recorded_payments.append({"method": method, "amount": _cents(amount) if amount is not None else None})
    if recorded_payments:
        metadata["payments"] = recorded_payments
    return metadata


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
    metadata = _receipt_metadata(draft.get("metadata"))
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
        quantity_unit = raw.get("quantity_unit")
        if quantity_unit == "":
            quantity_unit = None
        if quantity_unit not in (None, "piece", "kg"):
            raise ValidationError("invalid_quantity_unit")
        raw_rate = raw.get("unit_price")
        unit_price = None if raw_rate in (None, "") else _cents(raw_rate)
        barcode = raw.get("barcode")
        if barcode == "":
            barcode = None
        if barcode is not None and (not isinstance(barcode, str) or not ITEM_BARCODE.fullmatch(barcode)):
            raise ValidationError("invalid_barcode")
        amount = _cents(raw.get("amount"))
        line_discount = _cents(raw.get("discount", 0))
        if line_discount > amount:
            raise ValidationError("invalid_discount")
        chosen_category = raw.get("category")
        category = chosen_category if chosen_category in CATEGORY_NAMES else None
        items.append((name, category, str(quantity), amount, line_discount, quantity_unit, unit_price, barcode))
    subtotal = sum(item[3] - item[4] for item in items)
    if discount > subtotal:
        raise ValidationError("invalid_discount")
    adjustment = total - (subtotal - discount)

    with connect(path) as db:
        if request_id:
            # Receipts submitted by older clients keep their original retry fingerprint.
            fingerprint_items = [item[:-1] if item[-1] is None else item for item in items]
            fingerprint_items = [item[:5] if item[5:] == (None, None) else item for item in fingerprint_items]
            fingerprint_data = [merchant, purchased_on, total, discount, fingerprint_items]
            if metadata:
                fingerprint_data.append(metadata)
            fingerprint = hashlib.sha256(json.dumps(fingerprint_data).encode()).hexdigest()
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
        if metadata:
            db.execute("INSERT INTO receipt_metadata(receipt_id,data) VALUES(?,?)", (receipt, json.dumps(metadata)))
        for name, category, quantity, amount, line_discount, quantity_unit, unit_price, barcode in items:
            key = normalize(name)
            product = db.execute("SELECT id,category FROM products WHERE name_key=?", (key,)).fetchone()
            category = category or (product["category"] if product else categorize(name))
            if product:
                product_id = product["id"]
                db.execute("UPDATE products SET category=? WHERE id=?", (category, product_id))
            else:
                product_id = db.execute("INSERT INTO products(name,name_key,category) VALUES(?,?,?)",
                                        (name, key, category)).lastrowid
            db.execute(
                """INSERT INTO items(receipt_id,product_id,name,category,quantity,amount,discount,quantity_unit,unit_price,barcode)
                VALUES(?,?,?,?,?,?,?,?,?,?)""",
                (receipt, product_id, name, category, quantity, amount, line_discount, quantity_unit, unit_price, barcode),
            )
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
        metadata = db.execute("SELECT data FROM receipt_metadata WHERE receipt_id=?", (receipt_id,)).fetchone()
        return {**dict(receipt), "items": [dict(item) for item in items],
                "metadata": json.loads(metadata["data"]) if metadata else {}}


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
            """SELECT r.purchased_on, r.merchant, i.quantity, i.quantity_unit, i.unit_price, i.amount, i.discount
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
