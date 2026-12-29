import hashlib
import json
import re
import sqlite3
import unicodedata
from collections import Counter
from contextlib import contextmanager
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


CATEGORY_PATTERNS = {
    # Match specific product types before broad categories such as produce and household.
    "baby_pets": (
        r"חיתול|טיטולים|תמ ל|מטרנה|סימילאק|נוטרילון|תחליף חלב|מזון לתינוק|מגבונים לתינוק|"
        r"(?:מזון|אוכל|חטיף|חטיפים) (?:לחיות|לכלב|לחתול)|חול לחתול|"
        r"\b(?:diapers?|nappies|baby formula|infant formula|baby food|baby wipes|"
        r"(?:pet|dog|cat) (?:food|treats?)|cat litter)\b"
    ),
    "snacks": (
        r"גליד[הת]|גלידות|ארטיק|קרטיב|סורבה|\b(?:ice creams?|popsicles?|sorbet)\b|"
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
    "prepared": r"פיצה|שניצל|\bpizzas?\b|\bschnitzel\b|\bready meals?\b",
    "drinks": r"מיץ|מים מינרל|משקה|סודה|יין|בירה|juice|sparkling water|soda|wine|beer",
    "produce": (
        r"אפונ[הת]|תירס|שעועית ירוקה|\b(?:peas|corn|green beans|broccoli|cauliflower)\b|"
        r"ירק|פירות|עגבני|מלפפון|תפוח|בננ|אבוקדו|בצל|גזר|פלפל|חסה|לימון|תות|תפוז|פאק צ וי|בוק צ וי|"
        r"\b(?:כרוב(?:ים|ית|יות)?|חציל(?:ים)?|בטט(?:ה|ות)|סלק|קישוא(?:ים)?|קולו?רבי|"
        r"גמב(?:ה|ות)|ברוקולי|דלע(?:ת|ות)|דלורית|לפת|צנון|צנוני(?:ת|ות)|שומר|סלרי|כרישה|אספרגוס)\b|"
        r"apple|banana|tomato|onion|carrot|cucumber|lettuce|berries|pepper|avocado"
    ),
    "dairy": r"חלב|יוגורט|גבינ|קוטג|ביצי|חמאה|שמנת|milk|yogurt|cheese|cottage|eggs|butter|cream",
    "bakery": r"לחם|פית[הו]|חל[הו]|לחמני|בייגל|מאפה|bread|pita|bagel|rolls|croissant",
    "protein": r"עוף|בקר|טונה|סלמון|בשר|דג(?:ים)?\b|\b(?:chicken|beef|tuna|salmon|meat|fish|turkey)\b",
    "pantry": r"אורז|קמח|פסטה|שמן|שיבולת|סוכר|מלח|קפה|תה ירוק|קטניות|חומוס|rice|flour|pasta|olive oil|oats|sugar|coffee|beans|chickpeas",
    "household": r"ניקוי|נייר טואלט|שקיות אשפה|detergent|toilet paper|cleaner|trash bags",
}
CATEGORY_NAMES = ("produce", "dairy", "protein", "pantry", "snacks", "household")
LEGACY_CATEGORY_GROUPS = {
    "bakery": "pantry", "deli": "pantry", "drinks": "pantry",
    "baby_pets": "household", "cleaning": "household",
    "personal_care": "household", "disposables": "household",
}
LEGACY_CATEGORY_NAMES = (*LEGACY_CATEGORY_GROUPS, "frozen", "other")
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


class DuplicateImport(Exception):
    def __init__(self, matches):
        self.matches = matches


ALERT_DEFAULTS = {"increases": True, "decreases": True, "threshold": 10, "min_purchases": 3}

def normalize(name):
    name = "".join(char for char in unicodedata.normalize("NFKC", name).casefold()
                   if unicodedata.category(char) not in {"Mn", "Cf"})
    return " ".join(re.sub(r"[^\w]+", " ", name).split())


def category_hint(name):
    name = normalize(name)
    return next((category for category, pattern in CATEGORY_PATTERNS.items() if re.search(pattern, name)), None)


def categorize(name):
    hint = category_hint(name)
    return LEGACY_CATEGORY_GROUPS.get(hint, hint if hint in CATEGORY_NAMES else "pantry")


def normalize_category(category, name):
    if category in CATEGORY_NAMES:
        return category
    if isinstance(category, str) and category in LEGACY_CATEGORY_GROUPS:
        return LEGACY_CATEGORY_GROUPS[category]
    return categorize(name)


def product_name_key(name):
    name = "".join(char for char in unicodedata.normalize("NFKC", name).casefold()
                   if unicodedata.category(char) not in {"Mn", "Cf"})
    name = name.translate(str.maketrans({"׳": "'", "״": '"', "’": "'", "“": '"', "”": '"'}))
    for abbreviation, full in ((r'תמ"ל', "תרכובת מזון לתינוקות"), (r'חד"פ', "חד פעמי"),
                               (r'תפו"א', "תפוח אדמה")):
        name = re.sub(rf"(?<!\w){abbreviation}(?!\w)", full, name)
    name = re.sub(r"(?<=\d)[×x](?=\d)|×", " x ", name)
    # Expand only measurement abbreviations next to a number. Keep size, fat,
    # flavor, brand and pack counts in the identity.
    for pattern, unit in ((r"ג(?:ר(?:ם)?)?", "גרם"), (r"""ק[\s'"]*ג""", "קילוגרם"),
                          (r"""מ[\s'"]*ל""", "מיליליטר"), (r"ל(?:יטר)?", "ליטר")):
        name = re.sub(rf"""(\d)\s*(?:{pattern})['"]?(?!\w)""", rf"\1 {unit}", name)
    tokens = re.findall(r"""\d+(?:[.,]\d+)?(?:\s*%)?|[^\W\d_]+(?:['"][^\W\d_]+)*|[%&+/]""", name)
    return " ".join(re.sub(r"\s+", "", token).replace(",", ".") for token in tokens)


def global_barcode(barcode):
    if barcode is None or not re.fullmatch(r"[0-9]{8}|[0-9]{12,14}", barcode):
        return None
    check = sum(int(digit) * (3 if index % 2 == 0 else 1)
                for index, digit in enumerate(reversed(barcode[:-1])))
    if (check + int(barcode[-1])) % 10 or len(set(barcode)) == 1:
        return None
    # Restricted circulation numbers may encode a store SKU, weight or price.
    if len(barcode) == 8 and barcode.startswith("2"):
        return None
    ean_prefix = barcode.zfill(14)[1:3]
    if ean_prefix in {"02", "04", "05", "98", "99"} or 20 <= int(ean_prefix) <= 29:
        return None
    return barcode.zfill(14)


def product_identity(name, barcode, quantity_unit, merchant_key):
    if code := global_barcode(barcode):
        return f"gtin:{code}"
    name_key = product_name_key(name) or normalize(name)
    unit = "kg" if quantity_unit == "kg" else "item"
    if barcode:
        return "local:" + json.dumps([merchant_key, barcode.upper(), unit, name_key], ensure_ascii=False)
    return f"name:{unit}:{name_key}"


def resolve_product(db, name, category, quantity_unit, barcode, merchant_key, legacy_id=None):
    key = product_identity(name, barcode, quantity_unit, merchant_key)
    product = db.execute("SELECT id,category FROM products WHERE name_key=?", (key,)).fetchone()
    category = category or (product["category"] if product else categorize(name))
    if product:
        product_id = product["id"]
        db.execute("UPDATE products SET category=? WHERE id=?", (category, product_id))
    elif legacy_id is not None and db.execute(
        "UPDATE products SET name=?,name_key=?,category=? WHERE id=? AND name_key=?",
        (name, key, category, legacy_id, f"legacy:{legacy_id}"),
    ).rowcount:
        product_id = legacy_id
    else:
        product_id = db.execute("INSERT INTO products(name,name_key,category) VALUES(?,?,?)",
                                (name, key, category)).lastrowid
    return product_id, category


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
CREATE TABLE IF NOT EXISTS receipt_photos (
    receipt_id INTEGER PRIMARY KEY REFERENCES receipts(id) ON DELETE CASCADE,
    jpeg BLOB NOT NULL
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
CREATE TABLE IF NOT EXISTS receipt_sequence (
    singleton INTEGER PRIMARY KEY CHECK(singleton=1),
    last_id INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS preferences (
    name TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS budgets (
    month TEXT NOT NULL,
    category TEXT NOT NULL,
    amount INTEGER NOT NULL CHECK(amount > 0),
    PRIMARY KEY(month, category)
);
CREATE TABLE IF NOT EXISTS receipt_imports (
    receipt_id INTEGER PRIMARY KEY REFERENCES receipts(id) ON DELETE CASCADE,
    fingerprint TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS price_alerts (
    id INTEGER PRIMARY KEY,
    receipt_id INTEGER NOT NULL REFERENCES receipts(id) ON DELETE CASCADE,
    previous_receipt_id INTEGER NOT NULL REFERENCES receipts(id) ON DELETE CASCADE,
    product_id INTEGER NOT NULL REFERENCES products(id),
    quantity_unit TEXT NOT NULL,
    previous_rate INTEGER NOT NULL,
    current_rate INTEGER NOT NULL,
    is_read INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS receipts_date ON receipts(purchased_on);
CREATE INDEX IF NOT EXISTS items_receipt ON items(receipt_id);
CREATE INDEX IF NOT EXISTS items_product ON items(product_id);
CREATE INDEX IF NOT EXISTS save_requests_receipt ON save_requests(receipt_id);
CREATE INDEX IF NOT EXISTS receipt_imports_fingerprint ON receipt_imports(fingerprint);
CREATE INDEX IF NOT EXISTS price_alerts_receipt ON price_alerts(receipt_id);
CREATE INDEX IF NOT EXISTS price_alerts_previous ON price_alerts(previous_receipt_id);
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
        db.execute(
            """INSERT INTO receipt_sequence(singleton,last_id)
            VALUES(1, (SELECT COALESCE(MAX(id), 0) FROM receipts))
            ON CONFLICT(singleton) DO UPDATE SET last_id=MAX(receipt_sequence.last_id,excluded.last_id)"""
        )
        columns = {column["name"] for column in db.execute("PRAGMA table_info(items)")}
        for name, kind in (("quantity_unit", "TEXT"), ("unit_price", "INTEGER"), ("barcode", "TEXT")):
            if name not in columns:
                db.execute(f"ALTER TABLE items ADD COLUMN {name} {kind}")
        version = db.execute("PRAGMA user_version").fetchone()[0]
        if version < 1:
            migrate_products(db)
        if version < 2:
            migrate_categories(db)
            db.execute("PRAGMA user_version = 2")


def migrate_categories(db):
    columns = {column["name"] for column in db.execute("PRAGMA table_info(items)")}
    if "original_category" not in columns:
        db.execute("ALTER TABLE items ADD COLUMN original_category TEXT")
    for row in db.execute("SELECT id,name,category FROM items").fetchall():
        category = normalize_category(row["category"], row["name"])
        if category != row["category"]:
            db.execute("UPDATE items SET category=?,original_category=? WHERE id=?",
                       (category, row["category"], row["id"]))

    for product in db.execute(
        """SELECT p.id,p.name,p.category,(
            SELECT i.category FROM items AS i JOIN receipts AS r ON r.id=i.receipt_id
            WHERE i.product_id=p.id ORDER BY r.purchased_on DESC,i.id DESC LIMIT 1
        ) AS latest_category FROM products AS p"""
    ).fetchall():
        category = product["latest_category"] or normalize_category(product["category"], product["name"])
        db.execute("UPDATE products SET category=? WHERE id=?", (category, product["id"]))

    for row in db.execute("SELECT month,category,amount FROM budgets").fetchall():
        category = row["category"]
        if category in (*CATEGORY_NAMES, "overall"):
            continue
        db.execute(
            """INSERT INTO budgets(month,category,amount) VALUES(?,?,?)
            ON CONFLICT(month,category) DO UPDATE SET amount=budgets.amount+excluded.amount""",
            (row["month"], LEGACY_CATEGORY_GROUPS.get(category, "pantry"), row["amount"]),
        )
        db.execute("DELETE FROM budgets WHERE month=? AND category=?", (row["month"], category))


def migrate_products(db):
    db.execute("UPDATE products SET name_key='legacy:' || id")
    rows = db.execute(
        """SELECT i.id,i.product_id,i.name,i.category,i.quantity_unit,i.barcode,r.merchant_key
        FROM items AS i JOIN receipts AS r ON r.id=i.receipt_id ORDER BY i.id"""
    ).fetchall()
    for row in rows:
        product_id, _ = resolve_product(db, row["name"], row["category"], row["quantity_unit"],
                                        row["barcode"], row["merchant_key"], row["product_id"])
        if product_id != row["product_id"]:
            db.execute("UPDATE items SET product_id=? WHERE id=?", (product_id, row["id"]))
    db.execute("DELETE FROM products WHERE name_key='legacy:' || id")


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


def _import_matches(db, fingerprint, merchant_key, purchased_on, total, discount, metadata, items):
    matches = {row["id"]: dict(row) for row in db.execute(
        """SELECT r.id,r.merchant,r.purchased_on,r.total FROM receipts AS r
        JOIN receipt_imports AS imported ON imported.receipt_id=r.id WHERE imported.fingerprint=?""", (fingerprint,),
    )}
    def basket(lines, use_barcode):
        return Counter(
            ((global_barcode(barcode) if use_barcode else None) or product_name_key(name),
             unit == "kg", Decimal(quantity), amount, item_discount)
            for name, quantity, amount, item_discount, unit, barcode in lines
        )

    imported = [(name, quantity, amount, item_discount, unit, barcode)
                for name, _, quantity, amount, item_discount, unit, _, barcode in items]
    imported_baskets = [basket(imported, use_barcode) for use_barcode in (False, True)]
    for candidate in db.execute(
        """SELECT r.id,r.merchant,r.purchased_on,r.total,r.discount,m.data FROM receipts AS r
        LEFT JOIN receipt_metadata AS m ON m.receipt_id=r.id WHERE r.purchased_on=? AND r.merchant_key=?""",
        (purchased_on, merchant_key),
    ):
        if candidate["id"] in matches:
            continue
        old = json.loads(candidate["data"]) if candidate["data"] else {}
        if all(data.get("store_address") for data in (metadata, old)) and (
            normalize(metadata["store_address"]) != normalize(old["store_address"])
        ):
            continue
        numbers = [(normalize(metadata[key]), normalize(old[key])) for key in ("receipt_number", "tax_invoice_number")
                   if metadata.get(key) and old.get(key)]
        if any(left != right for left, right in numbers):
            continue
        if not any(left and left == right for left, right in numbers):
            if (candidate["total"], candidate["discount"]) != (total, discount):
                continue
            lines = db.execute("SELECT name,quantity,amount,discount,quantity_unit,barcode FROM items WHERE receipt_id=?",
                               (candidate["id"],)).fetchall()
            if not any(expected == basket(lines, use_barcode)
                       for use_barcode, expected in enumerate(imported_baskets)):
                continue
        matches[candidate["id"]] = {key: candidate[key] for key in ("id", "merchant", "purchased_on", "total")}
    return [matches[key] for key in sorted(matches, reverse=True)]


def _alert_settings(db):
    row = db.execute("SELECT value FROM preferences WHERE name='price_alerts'").fetchone()
    return json.loads(row["value"]) if row else ALERT_DEFAULTS.copy()


def alert_settings(path, settings):
    if not isinstance(settings, dict) or settings.keys() != ALERT_DEFAULTS.keys() or any(
        type(settings[key]) is not bool for key in ("increases", "decreases")
    ) or any(type(settings[key]) is not int or not low <= settings[key] <= high
             for key, low, high in (("threshold", 1, 100), ("min_purchases", 2, 30))):
        raise ValidationError("invalid_alert_settings")
    preferences(path, {"price_alerts": json.dumps(settings)})
    return settings


def price_alerts(path):
    with connect(path) as db:
        db.execute("BEGIN")
        rows = db.execute(
            """SELECT a.*,p.name,r.merchant,r.purchased_on,previous.purchased_on AS previous_date
            FROM price_alerts AS a JOIN products AS p ON p.id=a.product_id
            JOIN receipts AS r ON r.id=a.receipt_id JOIN receipts AS previous ON previous.id=a.previous_receipt_id
            ORDER BY a.is_read,a.id DESC LIMIT 50"""
        ).fetchall()
        unread = db.execute("SELECT COUNT(*) FROM price_alerts WHERE is_read=0").fetchone()[0]
        return {"settings": _alert_settings(db), "alerts": [dict(row) for row in rows], "unread": unread}


def mark_price_alerts_read(path):
    with connect(path) as db:
        db.execute("UPDATE price_alerts SET is_read=1 WHERE is_read=0")


def _record_price_alerts(db, receipt_id, merchant_key, purchased_on, products=None):
    settings = _alert_settings(db)
    if not (settings["increases"] or settings["decreases"]):
        return
    start = date.fromordinal(max(1, date.fromisoformat(purchased_on).toordinal() - 89)).isoformat()
    if products is None:
        products = db.execute(
            "SELECT DISTINCT product_id,quantity_unit FROM items WHERE receipt_id=? AND quantity_unit IS NOT NULL",
            (receipt_id,),
        )
    for product_id, unit in products:
        recent = db.execute(
            """SELECT r.id,CAST(ROUND(SUM(i.amount-i.discount)/SUM(CAST(i.quantity AS REAL))) AS INTEGER) AS rate
            FROM items AS i JOIN receipts AS r ON r.id=i.receipt_id
            WHERE i.product_id=? AND i.quantity_unit=? AND r.merchant_key=? AND r.purchased_on>=?
            GROUP BY r.id ORDER BY r.purchased_on DESC,r.id DESC LIMIT ?""",
            (product_id, unit, merchant_key, start, settings["min_purchases"]),
        ).fetchall()
        if len(recent) < settings["min_purchases"] or recent[0]["id"] != receipt_id:
            continue
        current, previous = recent[0]["rate"], recent[1]["rate"]
        if not previous or current == previous or abs(current - previous) * 100 < previous * settings["threshold"]:
            continue
        if settings["increases" if current > previous else "decreases"]:
            db.execute(
                """INSERT INTO price_alerts(receipt_id,previous_receipt_id,product_id,quantity_unit,previous_rate,current_rate)
                VALUES(?,?,?,?,?,?)""", (receipt_id, recent[1]["id"], product_id, unit, previous, current),
            )


def _receipt_prices(db, receipt):
    return {
        (row["product_id"], row["quantity_unit"]): (row["net"], row["quantity"])
        for row in db.execute(
            """SELECT product_id,quantity_unit,SUM(amount-discount) AS net,SUM(CAST(quantity AS REAL)) AS quantity
            FROM items WHERE receipt_id=? AND quantity_unit IS NOT NULL GROUP BY product_id,quantity_unit""",
            (receipt,),
        )
    }


def save(path, draft, *, receipt_id=None, photo=None):
    if not isinstance(draft, dict):
        raise ValidationError("invalid_receipt")
    request_id = draft.get("requestId") if receipt_id is None else None
    if request_id is not None and (not isinstance(request_id, str) or not re.fullmatch(r"[a-f0-9]{32}", request_id)):
        raise ValidationError("invalid_receipt")
    imported = draft.get("importFingerprint") if receipt_id is None else None
    confirmed = draft.get("confirmedImportMatches", []) if receipt_id is None else []
    if imported is not None and (not isinstance(imported, str) or not re.fullmatch(r"[a-f0-9]{64}", imported)):
        raise ValidationError("invalid_import")
    if not isinstance(confirmed, list) or any(type(candidate) is not int or candidate <= 0 for candidate in confirmed):
        raise ValidationError("invalid_import")
    merchant = _name(draft.get("merchant"), "invalid_merchant")
    merchant_key = normalize(merchant)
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
        category = chosen_category if chosen_category in (*CATEGORY_NAMES, *LEGACY_CATEGORY_NAMES) else None
        items.append((name, category, str(quantity), amount, line_discount, quantity_unit, unit_price, barcode))
    subtotal = sum(item[3] - item[4] for item in items)
    if discount > subtotal:
        raise ValidationError("invalid_discount")
    adjustment = total - (subtotal - discount)

    with connect(path) as db:
        db.execute("BEGIN IMMEDIATE")
        if request_id:
            # Receipts submitted by older clients keep their original retry fingerprint.
            fingerprint_items = [item[:-1] if item[-1] is None else item for item in items]
            fingerprint_items = [item[:5] if item[5:] == (None, None) else item for item in fingerprint_items]
            fingerprint_data = [merchant, purchased_on, total, discount, fingerprint_items]
            if metadata:
                fingerprint_data.append(metadata)
            if imported:
                fingerprint_data.append(imported)
            fingerprint = hashlib.sha256(json.dumps(fingerprint_data).encode()).hexdigest()
            existing = db.execute("SELECT fingerprint,receipt_id FROM save_requests WHERE request_id=?",
                                  (request_id,)).fetchone()
            if existing:
                if existing["fingerprint"] != fingerprint:
                    raise ValidationError("receipt_already_saved")
                return existing["receipt_id"]
        if imported:
            matches = _import_matches(db, imported, merchant_key, purchased_on, total, discount, metadata, items)
            if any(match["id"] not in confirmed for match in matches):
                raise DuplicateImport(matches)
        old_items = []
        if receipt_id is None:
            # A stale receipt link must never point to a different receipt after deletion.
            receipt = db.execute("UPDATE receipt_sequence SET last_id=last_id+1 RETURNING last_id").fetchone()[0]
            db.execute(
                "INSERT INTO receipts(id,merchant,merchant_key,purchased_on,total,discount,adjustment) VALUES(?,?,?,?,?,?,?)",
                (receipt, merchant, merchant_key, purchased_on, total, discount, adjustment),
            )
        else:
            receipt = receipt_id
            previous = db.execute("SELECT merchant_key,purchased_on FROM receipts WHERE id=?", (receipt,)).fetchone()
            if previous is None:
                return None
            old_items = db.execute("SELECT id,product_id,category,original_category FROM items WHERE receipt_id=? ORDER BY id", (receipt,)).fetchall()
            old_prices = _receipt_prices(db, receipt)
            db.execute(
                "UPDATE receipts SET merchant=?,merchant_key=?,purchased_on=?,total=?,discount=?,adjustment=? WHERE id=?",
                (merchant, merchant_key, purchased_on, total, discount, adjustment, receipt),
            )
            db.execute("DELETE FROM items WHERE receipt_id=?", (receipt,))
            db.execute("DELETE FROM receipt_metadata WHERE receipt_id=?", (receipt,))
        if metadata:
            db.execute("INSERT INTO receipt_metadata(receipt_id,data) VALUES(?,?)", (receipt, json.dumps(metadata)))
        if photo is not None:
            db.execute("""INSERT INTO receipt_photos(receipt_id,jpeg) VALUES(?,?)
                       ON CONFLICT(receipt_id) DO UPDATE SET jpeg=excluded.jpeg""", (receipt, photo))
        if imported:
            db.execute("INSERT INTO receipt_imports(receipt_id,fingerprint) VALUES(?,?)", (receipt, imported))
        affected_products = {row["product_id"] for row in old_items}
        for index, (name, category, quantity, amount, line_discount, quantity_unit, unit_price, barcode) in enumerate(items):
            old_item = old_items[index] if index < len(old_items) else None
            original = category if category in LEGACY_CATEGORY_NAMES else None
            if original:
                category = normalize_category(original, name)
            product_id, category = resolve_product(db, name, category, quantity_unit, barcode, merchant_key)
            affected_products.add(product_id)
            if (not original and old_item and old_item["product_id"] == product_id
                    and old_item["category"] == category):
                original = old_item["original_category"]
            if not original:
                hint = category_hint(name)
                if hint in LEGACY_CATEGORY_GROUPS and LEGACY_CATEGORY_GROUPS[hint] == category:
                    original = hint
            db.execute(
                """INSERT INTO items(
                    id,receipt_id,product_id,name,category,quantity,amount,discount,quantity_unit,unit_price,barcode,original_category
                ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""",
                (old_item["id"] if old_item else None, receipt, product_id, name, category,
                 quantity, amount, line_discount, quantity_unit, unit_price, barcode, original),
            )
        if request_id:
            db.execute("INSERT INTO save_requests(request_id,fingerprint,receipt_id) VALUES(?,?,?)",
                       (request_id, fingerprint, receipt))
        if receipt_id is None:
            _record_price_alerts(db, receipt, merchant_key, purchased_on)
        else:
            new_prices = _receipt_prices(db, receipt)
            same_trip = tuple(previous) == (merchant_key, purchased_on)
            changed_prices = {key for key in old_prices.keys() | new_prices.keys()
                              if not same_trip or old_prices.get(key) != new_prices.get(key)}
            for product_id, unit in changed_prices:
                db.execute(
                    """DELETE FROM price_alerts WHERE product_id=? AND quantity_unit=?
                    AND (receipt_id=? OR previous_receipt_id=?)""", (product_id, unit, receipt, receipt),
                )
            _refresh_products(db, affected_products)
            _record_price_alerts(db, receipt, merchant_key, purchased_on, sorted(changed_prices & new_prices.keys()))
    return receipt


def _refresh_products(db, products):
    for product_id in products:
        first = db.execute("SELECT name FROM items WHERE product_id=? ORDER BY id LIMIT 1", (product_id,)).fetchone()
        if first is None:
            db.execute("DELETE FROM products WHERE id=?", (product_id,))
        else:
            latest = db.execute("SELECT category FROM items WHERE product_id=? ORDER BY id DESC LIMIT 1",
                                (product_id,)).fetchone()
            db.execute("UPDATE products SET name=?,category=? WHERE id=?",
                       (first["name"], latest["category"], product_id))


def delete_receipt(path, receipt_id):
    with connect(path) as db:
        db.execute("BEGIN IMMEDIATE")
        products = db.execute("SELECT DISTINCT product_id FROM items WHERE receipt_id=?", (receipt_id,)).fetchall()
        db.execute("DELETE FROM items WHERE receipt_id=?", (receipt_id,))
        db.execute("DELETE FROM receipt_metadata WHERE receipt_id=?", (receipt_id,))
        db.execute("DELETE FROM save_requests WHERE receipt_id=?", (receipt_id,))
        db.execute("DELETE FROM receipts WHERE id=?", (receipt_id,))
        _refresh_products(db, (product["product_id"] for product in products))


def delete_all_data(path):
    with connect(path) as db:
        db.execute("BEGIN IMMEDIATE")
        # Keep the receipt ID counter so links opened before the reset cannot target new receipts.
        for table in ("items", "receipt_metadata", "save_requests", "receipts", "products", "budgets", "preferences"):
            db.execute(f"DELETE FROM {table}")


def detail(path, receipt_id):
    with connect(path) as db:
        db.execute("BEGIN")
        receipt = db.execute(
            """SELECT r.*, EXISTS(SELECT 1 FROM receipt_photos WHERE receipt_id=r.id) AS has_photo
            FROM receipts AS r WHERE r.id=?""", (receipt_id,),
        ).fetchone()
        if receipt is None:
            return None
        items = db.execute("SELECT * FROM items WHERE receipt_id=? ORDER BY id", (receipt_id,))
        metadata = db.execute("SELECT data FROM receipt_metadata WHERE receipt_id=?", (receipt_id,)).fetchone()
        return {**dict(receipt), "items": [dict(item) for item in items],
                "metadata": json.loads(metadata["data"]) if metadata else {}}


def receipt_photo(path, receipt_id):
    with connect(path) as db:
        photo = db.execute("SELECT jpeg FROM receipt_photos WHERE receipt_id=?", (receipt_id,)).fetchone()
        return photo["jpeg"] if photo else None


def journal(path, month):
    with connect(path) as db:
        db.execute("BEGIN")
        return _journal(db, month, include_breakdown=True)


def _receipt_rows(db, month=None, recent=False):
    month_filter = "WHERE r.purchased_on BETWEEN ? AND ?" if month is not None else ""
    order = "ORDER BY r.id DESC LIMIT 5" if recent else "ORDER BY r.purchased_on DESC,r.id DESC"
    dates = (month + "-01", month + "-31") if month is not None else ()
    return [dict(row) for row in db.execute(
        f"""SELECT r.*, (SELECT COUNT(*) FROM items AS i WHERE i.receipt_id=r.id) AS item_count
        FROM receipts AS r {month_filter} {order}""", dates,
    )]


def receipts(path, month=None):
    with connect(path) as db:
        return _receipt_rows(db, month)


def _journal(db, month, include_breakdown=False):
    receipts = _receipt_rows(db, month)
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
    result = {"receipts": receipts, "categories": categories,
              "stores": sorted(stores.values(), key=lambda row: -row["total"]),
              "total": sum(row["total"] for row in receipts)}
    if include_breakdown:
        breakdown = {}
        for row in db.execute(
            """SELECT i.category,i.original_category,
                CASE WHEN i.original_category IS NULL THEN i.name END AS name,
                SUM(i.amount-i.discount) AS total
            FROM items AS i JOIN receipts AS r ON r.id=i.receipt_id
            WHERE r.purchased_on BETWEEN ? AND ?
            GROUP BY 1,2,3 ORDER BY total DESC,i.original_category,name""",
            (month + "-01", month + "-31"),
        ):
            breakdown.setdefault(row["category"], []).append({
                "category": row["original_category"], "name": row["name"], "total": row["total"],
            })
        result["category_breakdown"] = breakdown
    return result


# Resolve matches from current receipts so edits and new conflicting barcodes
# take effect without rewriting saved product identities.
COMPARISON_MATCHES = """
    barcode_names AS (
        SELECT product_name_key(i.name) AS normalized_name, i.quantity_unit, MIN(i.product_id) AS product_id
        FROM items AS i JOIN products AS p ON p.id=i.product_id
        WHERE :compare AND p.name_key LIKE 'gtin:%' AND i.quantity_unit IS NOT NULL
        GROUP BY normalized_name,i.quantity_unit
        HAVING normalized_name <> '' AND COUNT(DISTINCT i.product_id)=1
    ), comparison_matches AS (
        SELECT i.id,matched.product_id
        FROM items AS i JOIN barcode_names AS matched
            ON matched.normalized_name=product_name_key(i.name) AND matched.quantity_unit=i.quantity_unit
        WHERE i.barcode IS NULL
    )
"""


def products(path, query, comparable=False, category=""):
    query = query.strip()
    code = global_barcode(query)
    with connect(path) as db:
        db.create_function("product_name_key", 1, product_name_key, deterministic=True)
        db.create_function("normalize", 1, normalize, deterministic=True)
        return [dict(row) for row in db.execute(
            f"""WITH {COMPARISON_MATCHES}, product_items AS (
                SELECT i.id,i.receipt_id,i.name,i.barcode,i.quantity_unit,
                    COALESCE(matched.product_id,i.product_id) AS product_id
                FROM items AS i LEFT JOIN comparison_matches AS matched ON matched.id=i.id
            )
            SELECT p.id,p.name,p.category,COUNT(i.id) AS purchases,MIN(i.barcode) AS barcode,
                CASE WHEN p.name_key LIKE 'local:%' THEN MIN(r.merchant) END AS merchant
            FROM products AS p JOIN product_items AS i ON i.product_id=p.id JOIN receipts AS r ON r.id=i.receipt_id
            WHERE (:category = '' OR p.category = :category) AND (NOT :compare OR p.id IN (
                SELECT priced.product_id FROM product_items AS priced JOIN receipts AS sale ON sale.id=priced.receipt_id
                WHERE priced.quantity_unit IS NOT NULL
                GROUP BY priced.product_id,priced.quantity_unit HAVING COUNT(DISTINCT sale.merchant_key)>1
            ))
            GROUP BY p.id
            HAVING :query = '' OR MAX(instr(normalize(i.name), :normalized)) > 0
                OR MAX(instr(product_name_key(i.name), :name)) > 0 OR MAX(instr(upper(i.barcode), :barcode)) > 0
                OR p.name_key=:gtin
            ORDER BY p.name COLLATE NOCASE,p.id""",
            {"category": category, "compare": comparable, "query": query, "normalized": normalize(query) or query,
             "name": product_name_key(query) or query, "barcode": query.upper(), "gtin": f"gtin:{code}"},
        )]


def prices(path, product_id, summary=False):
    with connect(path) as db:
        db.create_function("product_name_key", 1, product_name_key, deterministic=True)
        rows = db.execute(
            f"""WITH {COMPARISON_MATCHES}, lines AS (
                SELECT r.purchased_on,r.merchant,r.merchant_key,i.receipt_id,i.id,i.quantity,i.quantity_unit,
                    i.unit_price,i.amount,i.discount,
                    CAST(ROUND((i.amount-i.discount) / CAST(i.quantity AS REAL)) AS INTEGER) AS effective_rate
                FROM items AS i JOIN receipts AS r ON r.id=i.receipt_id
                WHERE i.product_id=:product_id OR i.id IN (
                    SELECT id FROM comparison_matches WHERE product_id=:product_id
                )
            ), purchase_rates AS (
                SELECT receipt_id,purchased_on,merchant,merchant_key,quantity_unit,
                    CAST(ROUND(SUM(amount-discount) / SUM(CAST(quantity AS REAL))) AS INTEGER) AS purchase_rate
                FROM lines GROUP BY receipt_id,quantity_unit
            ), ranked AS (
                SELECT *, ROW_NUMBER() OVER recent AS store_rank,
                    LEAD(purchase_rate) OVER recent AS previous_rate
                FROM purchase_rates WINDOW recent AS (
                    PARTITION BY merchant_key,quantity_unit ORDER BY purchased_on DESC,receipt_id DESC
                )
            )
            SELECT lines.purchased_on,lines.merchant,lines.merchant_key,lines.quantity,lines.quantity_unit,lines.unit_price,
                lines.amount,lines.discount,lines.effective_rate,ranked.store_rank,ranked.purchase_rate,
                lines.effective_rate-ranked.previous_rate AS rate_change,lines.receipt_id
            FROM lines JOIN ranked ON lines.receipt_id=ranked.receipt_id AND lines.quantity_unit IS ranked.quantity_unit
            ORDER BY lines.purchased_on DESC,lines.id DESC""", {"product_id": product_id, "compare": summary},
        )
        history = []
        latest = []
        lows = {}
        shown = set()
        for row in rows:
            if len(history) < 100:
                history.append({key: row[key] for key in (
                    "purchased_on", "merchant", "quantity", "quantity_unit", "unit_price",
                    "amount", "discount", "effective_rate", "rate_change",
                )})
            elif not summary:
                break
            purchase = (row["receipt_id"], row["quantity_unit"])
            if summary and row["store_rank"] == 1 and purchase not in shown:
                shown.add(purchase)
                latest.append(row)
            if summary and row["quantity_unit"] is not None:
                key = (row["merchant_key"], row["quantity_unit"])
                if key not in lows or row["purchase_rate"] < lows[key]["purchase_rate"]:
                    lows[key] = row
        if summary:
            stores = []
            for row in latest:
                store = {"merchant": row["merchant"], "purchased_on": row["purchased_on"],
                         "quantity_unit": row["quantity_unit"], "effective_rate": row["purchase_rate"]}
                if row["quantity_unit"] is not None:
                    low = lows[(row["merchant_key"], row["quantity_unit"])]
                    store.update(recorded_low=low["purchase_rate"], recorded_low_date=low["purchased_on"])
                stores.append(store)
            return {"history": history, "stores": stores}
        return history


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
