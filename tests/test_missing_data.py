import sqlite3
import unittest
from unittest.mock import patch

from agents.inventory_agent import check_inventory
from agents.order_agent import manage_order
from agents.pricing_agent import optimize_pricing


class MissingDataTests(unittest.TestCase):
    def test_missing_rows_close_connection_and_do_not_trigger_orders(self):
        for module, call in [
            ("inventory_agent", check_inventory),
            ("inventory_agent", manage_order),
            ("pricing_agent", optimize_pricing),
        ]:
            with self.subTest(agent=call.__name__):
                db = sqlite3.connect(":memory:")
                db.execute("CREATE TABLE Inventory(ProductID, StoreID, StockLevels, ReorderPoint)")
                db.execute("CREATE TABLE Pricing(ProductID, StoreID, Price, CompetitorPrices)")
                with patch(f"agents.{module}.get_db_connection", return_value=db):
                    self.assertIn("unavailable", call(1, 2).lower())
                with self.assertRaises(sqlite3.ProgrammingError):
                    db.execute("SELECT 1")

    def test_zero_stock_still_needs_reordering(self):
        db = sqlite3.connect(":memory:")
        db.execute("CREATE TABLE Inventory(ProductID, StoreID, StockLevels, ReorderPoint)")
        db.execute("INSERT INTO Inventory VALUES (1, 2, 0, 5)")
        with patch("agents.inventory_agent.get_db_connection", return_value=db):
            self.assertEqual(check_inventory(1, 2), "Reorder Needed")
