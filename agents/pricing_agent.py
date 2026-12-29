from contextlib import closing

from utils.db_connector import get_db_connection


def optimize_pricing(product_id, store_id):
    with closing(get_db_connection()) as conn:
        row = conn.execute(
            "SELECT Price, CompetitorPrices FROM Pricing WHERE ProductID=? AND StoreID=?",
            (product_id, store_id),
        ).fetchone()
    if row is None or None in row:
        return "Pricing data unavailable"
    price, competitor_price = row
    return f"Consider reducing price by {0.1 * price}" if price > competitor_price else "Price is optimal"
