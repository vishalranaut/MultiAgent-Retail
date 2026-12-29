from contextlib import closing

from utils.db_connector import get_db_connection


def check_inventory(product_id, store_id):
    with closing(get_db_connection()) as conn:
        row = conn.execute(
            "SELECT StockLevels, ReorderPoint FROM Inventory WHERE ProductID=? AND StoreID=?",
            (product_id, store_id),
        ).fetchone()
    if row is None or None in row:
        return "Inventory data unavailable"
    stock, reorder_point = row
    return "Reorder Needed" if stock < reorder_point else "Stock Sufficient"
