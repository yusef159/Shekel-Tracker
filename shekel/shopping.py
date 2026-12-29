"""Saved shopping lists and basket estimates derived from receipt history."""

import json
import math
from collections import defaultdict
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from . import storage


STALE_AFTER_DAYS = 60
HALF_LIFE_DAYS = 30
UNITS = ("piece", "kg")


def save_item(path, data, item_id=None):
    fields = {"name", "product_id", "quantity", "unit", "checked"}
    if not isinstance(data, dict) or not data or data.keys() - fields:
        raise storage.ValidationError("invalid_shopping_item")
    with storage.connect(path) as db:
        db.execute("BEGIN IMMEDIATE")
        item = {"checked": False, "product_key": None}
        if item_id is not None:
            existing = db.execute("SELECT * FROM shopping_items WHERE id=?", (item_id,)).fetchone()
            if existing is None:
                return None
            item = {**dict(existing), "checked": bool(existing["checked"])}
        item.update(data)

        if "product_id" in data:
            product_id = data["product_id"]
            item["product_key"] = None
            if product_id is not None:
                group = storage.comparison_groups(db).get(product_id) if type(product_id) is int else None
                if group is None:
                    raise storage.ValidationError("product_unavailable")
                item.update(name=group["name"], product_key=group["key"])

        name = storage._name(item.get("name"), "invalid_shopping_item")
        unit = item.get("unit")
        if unit not in UNITS or not isinstance(item["checked"], bool):
            raise storage.ValidationError("invalid_shopping_item")
        quantity = storage._decimal(item.get("quantity"), 0 if unit == "piece" else 3, 100_000,
                                    "invalid_shopping_quantity")
        if not quantity:
            raise storage.ValidationError("invalid_shopping_quantity")
        values = (name, item["product_key"], format(quantity, "f"), unit, item["checked"])
        if item_id is None:
            return db.execute(
                "INSERT INTO shopping_items(name,product_key,quantity,unit,checked) VALUES(?,?,?,?,?)", values,
            ).lastrowid
        db.execute("UPDATE shopping_items SET name=?,product_key=?,quantity=?,unit=?,checked=? WHERE id=?",
                   (*values, item_id))
        return item_id


def delete_item(path, item_id):
    with storage.connect(path) as db:
        db.execute("DELETE FROM shopping_items WHERE id=?", (item_id,))


def cents(value):
    return int(value.to_integral_value(rounding=ROUND_HALF_UP))


def receipt_observations(db, membership, today):
    observations = defaultdict(list)
    for row in db.execute(
        """SELECT membership.value AS product, r.merchant_key, r.purchased_on, i.quantity_unit,
            SUM(i.amount-i.discount) AS net, SUM(CAST(i.quantity AS REAL)) AS quantity
        FROM json_each(?) AS membership
        JOIN items AS i ON i.product_id=CAST(membership.key AS INTEGER)
        JOIN receipts AS r ON r.id=i.receipt_id
        WHERE i.quantity_unit IN ('piece','kg') AND r.purchased_on<=?
        GROUP BY membership.value,r.id,i.quantity_unit
        ORDER BY r.purchased_on,r.id""", (json.dumps(membership), today.isoformat()),
    ):
        key = (row["product"], row["merchant_key"], row["quantity_unit"])
        quantity = Decimal(str(row["quantity"])).quantize(Decimal(".001"))
        observations[key].append((row["purchased_on"], Decimal(row["net"]), quantity))
    return observations


def price_evidence(purchases, today):
    daily = defaultdict(lambda: (Decimal(0), Decimal(0)))
    history = []
    previous = None
    for purchased_on, amount, quantity in purchases:
        net, count = daily[purchased_on]
        daily[purchased_on] = (net + amount, count + quantity)
        rate = cents(amount / quantity)
        history.append({"date": purchased_on, "rate": rate, "change": None if previous is None else rate - previous})
        previous = rate

    latest = history[-1]
    anchor = date.fromisoformat(latest["date"])
    # Relative weights preserve the same median and keep the newest weight at 1.
    weighted = sorted(
        (cents(net / count), 2 ** (-(anchor - date.fromisoformat(day)).days / HALF_LIFE_DAYS))
        for day, (net, count) in daily.items()
    )
    halfway = math.fsum(weight for _, weight in weighted) / 2
    accumulated = 0.0
    estimate = weighted[-1][0]
    for rate, weight in weighted:
        accumulated += weight
        if accumulated > halfway:
            estimate = rate
            break
    return {
        "estimate": estimate, "latest": latest, "history": history[::-1], "days": len(daily),
        "minimum": weighted[0][0], "maximum": weighted[-1][0],
        "stale": (today - anchor).days > STALE_AFTER_DAYS,
    }


def store_ranking(stores, items, observations, today):
    evidence = {key: price_evidence(purchases, today) for key, purchases in observations.items()}
    ranking = []
    for key, name in stores.items():
        lines = []
        for item in items:
            price = evidence.get((item["product_id"], key, item["unit"]))
            subtotal = None if price is None or price["stale"] else cents(Decimal(item["quantity"]) * price["estimate"])
            lines.append({"item_id": item["id"], "price": price, "subtotal": subtotal})
        priced = [line["subtotal"] for line in lines if line["subtotal"] is not None]
        ranking.append({"key": key, "name": name, "items": lines, "covered": len(priced),
                        "complete": len(priced) == len(items), "total": sum(priced) if priced else None})
    ranking.sort(key=lambda store: (
        not store["complete"], -store["covered"], store["total"] if store["complete"] else 0, store["key"],
    ))
    last_total = None
    for position, store in enumerate(ranking):
        if not store["complete"]:
            break
        if store["total"] != last_total:
            rank = position + 1
            last_total = store["total"]
        store["rank"] = rank
    return ranking


def recommend(stores, items):
    cheapest = defaultdict(dict)
    for store in stores:
        for line in store["items"]:
            item_id, subtotal = line["item_id"], line["subtotal"]
            if subtotal is None:
                continue
            options = cheapest[item_id]
            if options and subtotal < next(iter(options.values())):
                options.clear()
            if not options or subtotal == next(iter(options.values())):
                options[store["key"]] = subtotal

    missing = [item["id"] for item in items if item["id"] not in cheapest]
    total = sum(next(iter(options.values())) for options in cheapest.values()) if cheapest else None
    one_stop = [store["key"] for store in stores if store.get("rank") == 1]
    one_stop_total = stores[0]["total"] if one_stop else None
    remaining = set(cheapest)
    stops = []
    # When one store matches every cheapest price, use one stop. Otherwise
    # resolve equal prices by covering as many remaining lines at a stop as possible.
    while remaining:
        best = max(stores, key=lambda store: sum(store["key"] in cheapest[item_id] for item_id in remaining))
        key = best["key"]
        assigned = [{"item_id": item["id"], "subtotal": cheapest[item["id"]][key],
                     "tied_stores": [other for other in cheapest[item["id"]] if other != key]}
                    for item in items if item["id"] in remaining and key in cheapest[item["id"]]]
        stops.append({"store": key, "items": assigned, "total": sum(line["subtotal"] for line in assigned)})
        remaining.difference_update(line["item_id"] for line in assigned)
    return {
        "total": total, "missing": missing, "stops": stops,
        "one_stop": one_stop, "one_stop_total": one_stop_total,
        "savings": one_stop_total - total if one_stop and not missing else None,
    }


def shopping_list(path, today=None):
    today = today or date.today()
    with storage.connect(path) as db:
        db.execute("BEGIN")
        groups = storage.comparison_groups(db)
        by_key = {key: group for product_id, group in groups.items()
                  if product_id == group["id"] for key in group["keys"]}
        items = []
        for row in db.execute("SELECT * FROM shopping_items ORDER BY id"):
            group = by_key.get(row["product_key"])
            items.append({"id": row["id"], "name": group["name"] if group else row["name"],
                          "matched": group is not None, "product_id": group["id"] if group else None,
                          "quantity": row["quantity"], "unit": row["unit"], "checked": bool(row["checked"])})
        pending = [item for item in items if not item["checked"]]
        selected = {item["product_id"] for item in pending if item["matched"]}
        membership = {product_id: group["id"] for product_id, group in groups.items() if group["id"] in selected}
        stores = dict(db.execute(
            "SELECT merchant_key,merchant FROM receipts WHERE purchased_on<=? ORDER BY purchased_on,id",
            (today.isoformat(),),
        ).fetchall()) if pending else {}
        observations = receipt_observations(db, membership, today) if membership else {}
        ranking = store_ranking(stores, pending, observations, today)
    return {"items": items, "stores": ranking, "recommendation": recommend(ranking, pending)}
