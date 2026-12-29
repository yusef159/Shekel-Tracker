import tempfile
import unittest
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

from shekel import create_app, shopping, storage


class ShoppingListTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.database = Path(directory.name) / "shopping.sqlite3"
        self.client = create_app({"TESTING": True, "DATABASE": self.database}).test_client()
        self.headers = {"X-Shekel-Request": "1"}
        self.today = date.today()

    def purchase(self, store, name, price, *, days=0, unit="piece", discount="0", receipt_id=None):
        draft = {
            "merchant": store, "date": (self.today - timedelta(days=days)).isoformat(),
            "total": str(Decimal(price) - Decimal(discount)),
            "items": [{"name": name, "amount": price, "quantity": "1", "quantity_unit": unit, "discount": discount}],
        }
        return storage.save(self.database, draft, receipt_id=receipt_id)

    def add(self, name, quantity="1", unit="piece", matched=True):
        product_id = None
        if matched:
            product = next(row for row in storage.products(self.database, name) if row["name"] == name)
            product_id = product["id"]
        response = self.client.post("/api/shopping-list/items", headers=self.headers, json={
            "name": name, "quantity": quantity, "unit": unit, "product_id": product_id,
        })
        self.assertEqual(response.status_code, 201, response.json)
        return response.json["id"]

    def report(self):
        return self.client.get("/api/shopping-list").json

    def test_rank_complete_baskets_and_recommend_original_lowest_prices(self):
        self.purchase("A Market", "Banana", "8", unit="kg")
        self.purchase("A Market", "Milk", "6")
        self.purchase("B Market", "Banana", "9", unit="kg")
        self.purchase("B Market", "Milk", "5", discount="1")
        self.purchase("C Market", "Banana", "6", unit="kg")
        self.purchase("C Market", "Milk", "1", unit="kg")
        self.purchase("D Market", "Milk", "2", days=61)
        banana = self.add("Banana", "1.5", "kg")
        milk = self.add("Milk", "2")
        report = self.report()
        self.assertEqual([(store["name"], store["total"], store["covered"]) for store in report["stores"]],
                         [("B Market", 2150, 2), ("A Market", 2400, 2), ("C Market", 900, 1), ("D Market", None, 0)])
        rec = report["recommendation"]
        self.assertEqual((rec["total"], rec["one_stop_total"], rec["savings"]), (1700, 2150, 450))
        self.assertEqual({stop["store"]: [item["item_id"] for item in stop["items"]] for stop in rec["stops"]},
                         {"c market": [banana], "b market": [milk]})
        self.assertTrue(report["stores"][-1]["items"][1]["price"]["stale"])

        unknown = self.add("Olive oil", matched=False)
        report = self.report()
        self.assertEqual(report["recommendation"]["missing"], [unknown])
        self.assertEqual(report["recommendation"]["one_stop"], [])
        checked = self.client.put(f"/api/shopping-list/items/{milk}", headers=self.headers, json={"checked": True})
        self.assertEqual(checked.status_code, 200)
        self.assertEqual(self.report()["recommendation"]["total"], 900)

    def test_tied_complete_baskets_prefer_one_stop_and_persist_list(self):
        for store in ("A Market", "B Market"):
            self.purchase(store, "Bread", "7")
            self.purchase(store, "Milk", "4")
        self.add("Bread")
        item_id = self.add("Milk")
        report = self.report()
        self.assertEqual([row["rank"] for row in report["stores"]], [1, 1])
        self.assertEqual(report["recommendation"]["one_stop"], ["a market", "b market"])
        self.assertEqual([stop["store"] for stop in report["recommendation"]["stops"]], ["a market"])
        self.assertEqual(report["recommendation"]["savings"], 0)

        other_client = create_app({"TESTING": True, "DATABASE": self.database}).test_client()
        self.assertEqual(other_client.get("/api/shopping-list").json, report)
        self.assertEqual(other_client.put(f"/api/shopping-list/items/{item_id}", json={"checked": True}).status_code, 403)
        response = other_client.put(f"/api/shopping-list/items/{item_id}", headers=self.headers, json={"quantity": "1.5"})
        self.assertEqual(response.status_code, 422)
        self.assertEqual(other_client.delete(f"/api/shopping-list/items/{item_id}", headers=self.headers).status_code, 204)
        self.assertEqual(self.report()["recommendation"]["total"], 700)

    def test_split_can_complete_a_basket_no_single_store_covers(self):
        self.purchase("A Market", "Banana", "6", unit="kg")
        self.purchase("B Market", "Milk", "5")
        self.add("Banana", unit="kg")
        self.add("Milk")
        report = self.report()
        self.assertTrue(all(not store["complete"] for store in report["stores"]))
        recommendation = report["recommendation"]
        self.assertEqual(recommendation["missing"], [])
        self.assertEqual(recommendation["one_stop"], [])
        self.assertEqual(recommendation["total"], 1100)
        self.assertEqual(len(recommendation["stops"]), 2)

    def test_all_observations_and_latest_price_changes(self):
        for days in (12, 11, 10, 9, 8, 7, 6, 5):
            self.purchase("A Market", "Banana", "5", days=days)
        for days in (4, 3, 2, 1):
            self.purchase("A Market", "Banana", "8", days=days)
        current = self.purchase("A Market", "Banana", "7")
        self.add("Banana")
        price = self.report()["stores"][0]["items"][0]["price"]
        self.assertEqual((price["estimate"], price["days"]), (500, 13))
        self.assertEqual((price["latest"]["rate"], price["latest"]["change"]), (700, -100))
        self.assertEqual(price["history"][4]["change"], 300)
        self.assertEqual(price["history"][1]["change"], 0)

        self.purchase("A Market", "Banana", "10", receipt_id=current)
        self.assertEqual(self.report()["stores"][0]["items"][0]["price"]["latest"]["change"], 200)
        storage.delete_receipt(self.database, current)
        self.assertEqual(self.report()["stores"][0]["items"][0]["price"]["latest"]["rate"], 800)

    def test_saved_item_uses_linked_names_and_age_changes_recommendation(self):
        self.purchase("A Market", "Banana", "4", days=60, unit="kg")
        self.purchase("B Market", "Large banana", "7", unit="kg")
        self.add("Banana", unit="kg")
        with storage.connect(self.database) as db:
            groups = {group["name"]: group for group in storage.comparison_groups(db).values()}
        self.assertTrue(storage.link_products(
            self.database, groups["Banana"]["key"], groups["Large banana"]["key"], "Large banana",
        ))
        self.assertEqual(self.report()["items"][0]["name"], "Large banana")
        self.assertEqual(self.report()["recommendation"]["total"], 400)
        later = shopping.shopping_list(self.database, self.today + timedelta(days=1))
        self.assertEqual(later["recommendation"]["total"], 700)
        self.assertEqual(later["recommendation"]["one_stop"], ["b market"])

    def test_new_receipt_can_change_the_best_store(self):
        self.purchase("A Market", "Banana", "8", days=2, unit="kg")
        self.purchase("B Market", "Banana", "6", days=2, unit="kg")
        self.add("Banana", unit="kg")
        self.assertEqual(self.report()["recommendation"]["one_stop"], ["b market"])

        latest = self.purchase("A Market", "Banana", "5", unit="kg")
        report = self.report()
        self.assertEqual(report["recommendation"]["one_stop"], ["a market"])
        self.assertEqual(report["stores"][0]["items"][0]["price"]["latest"]["change"], -300)
        storage.delete_receipt(self.database, latest)
        self.assertEqual(self.report()["recommendation"]["one_stop"], ["b market"])
