from datetime import date

from . import storage


TREND_RANGES = {"6m": 6, "1y": 12, "2y": 24, "5y": 60, "all": None}


def validate_month(month):
    if not isinstance(month, str) or len(month) != 7 or date.fromisoformat(month + "-01").isoformat()[:7] != month:
        raise ValueError("invalid_date")
    return month


def recent_months(month, count=6):
    year, number = map(int, month.split("-"))
    end = (year - 1) * 12 + number - 1
    return [f"{index // 12 + 1:04d}-{index % 12 + 1:02d}" for index in range(max(0, end - count + 1), end + 1)]


def _spending_trend(db, month, trend_range):
    count = TREND_RANGES[trend_range]
    months = recent_months(month, count) if count is not None else []
    filters = "WHERE purchased_on BETWEEN ? AND ?" if months else ""
    dates = (months[0] + "-01", months[-1] + "-31") if months else ()
    monthly = {row["month"]: dict(row) for row in db.execute(
        f"""SELECT substr(purchased_on,1,7) AS month,SUM(total) AS total,COUNT(*) AS trips
        FROM receipts {filters} GROUP BY month ORDER BY month""", dates,
    )}
    if not months:
        return list(monthly.values())
    return [monthly.get(period, {"month": period, "total": 0, "trips": 0}) for period in months]


def spending_trend(path, month, trend_range):
    with storage.connect(path) as db:
        return _spending_trend(db, month, trend_range)


def compare_rows(current, previous, key, label):
    rows = {}
    for period, sources in (("current", current), ("previous", previous)):
        for source in sources:
            row = rows.setdefault(key(source), {"label": source[label], "current": 0, "previous": 0})
            row[period] = source["total"]
    for row in rows.values():
        row["change"] = row["current"] - row["previous"]
    return sorted(rows.values(), key=lambda row: (-max(abs(row["current"]), abs(row["previous"])), row["label"]))


def budget_rows(db, month, journal):
    totals = {row["category"]: row["total"] for row in journal["categories"]}
    totals["overall"] = journal["total"]
    rows = []
    for budget in db.execute("SELECT category,amount FROM budgets WHERE month=? ORDER BY category", (month,)):
        spent = totals.get(budget["category"], 0)
        limit = budget["amount"]
        if spent > limit:
            status = "exceeded"
        elif spent == limit:
            status = "reached"
        elif spent * 5 >= limit * 4:
            status = "approaching"
        else:
            status = "on_track"
        rows.append({**dict(budget), "spent": spent, "remaining": limit - spent, "status": status})
    return sorted(rows, key=lambda row: (row["category"] != "overall", row["category"]))


def budgets(path, month, changes=None):
    updates = {}
    if changes is not None:
        if not isinstance(changes, dict) or any(key not in (*storage.CATEGORY_NAMES, "overall") for key in changes):
            raise storage.ValidationError("invalid_budget")
        for category, value in changes.items():
            try:
                amount = storage._cents(value) if value is not None else None
            except storage.ValidationError as exc:
                raise storage.ValidationError("invalid_budget") from exc
            if amount == 0:
                raise storage.ValidationError("invalid_budget")
            updates[category] = amount

    with storage.connect(path) as db:
        db.execute("BEGIN IMMEDIATE" if updates else "BEGIN")
        for category, amount in updates.items():
            if amount is None:
                db.execute("DELETE FROM budgets WHERE month=? AND category=?", (month, category))
            else:
                db.execute(
                    """INSERT INTO budgets(month,category,amount) VALUES(?,?,?)
                    ON CONFLICT(month,category) DO UPDATE SET amount=excluded.amount""", (month, category, amount),
                )
        return budget_rows(db, month, storage._journal(db, month))


def overview(path, month, compare, trend_range="6m"):
    with storage.connect(path) as db:
        db.execute("BEGIN")
        current = storage._journal(db, month, include_breakdown=True)
        previous = current if month == compare else storage._journal(db, compare)
        trend = _spending_trend(db, month, trend_range)
        budget_progress = budget_rows(db, month, current)
        recent_receipts = storage._receipt_rows(db, recent=True)
    return {
        **current,
        "budgets": budget_progress,
        "recent_receipts": recent_receipts,
        "comparison": {
            "month": compare,
            "current_trips": len(current["receipts"]),
            "previous_trips": len(previous["receipts"]),
            "previous_total": previous["total"],
            "categories": compare_rows(current["categories"], previous["categories"],
                                       lambda row: row["category"], "category"),
            "stores": compare_rows(current["stores"], previous["stores"],
                                   lambda row: storage.normalize(row["merchant"]), "merchant"),
        },
        "trend": trend,
    }
