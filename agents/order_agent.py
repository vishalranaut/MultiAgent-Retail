from agents.inventory_agent import check_inventory

def manage_order(product_id, store_id):
    status = check_inventory(product_id, store_id)
    if status == "Reorder Needed":
        return f"Placing order for Product {product_id} at Store {store_id}"
    if status == "Stock Sufficient":
        return "No order needed"
    return status
