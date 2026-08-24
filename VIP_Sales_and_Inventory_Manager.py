INVENTORY = {
    "Laptop": {"price": 800, "stock": 4},
    "Mouse": {"price": 25, "stock": 15},
    "Keyboard": {"price": 45, "stock": 8},
    "Monitor": {"price": 200, "stock": 2},
}

def get_stock(Inventory, product):
    """Returns the stock of a product from the inventory."""
    return Inventory.get(product, {}).get("stock", 0)

def filter_vip_products(inventory):
    """Returns a filtered inventory with VIP products (price >= 100)."""
    return {product: values.get("price") * 0.9 for product, values in inventory.items() if values.get("price", 0) >= 100}

def generate_alert_list(inventory):
    """Returns a list of products with low stock (stock < 5)."""
    return [product.upper() for product, values in inventory.items() if values.get("stock", 0) < 5]

def save_report(alerts, vip_products):
    """Saves the alerts and VIP products to a report file."""
    with open("store_report.txt", "w") as file:
        file.write("--- LOW STOCK ALERTS ---\n")
        for alert in alerts:
            file.write(f"{alert}\n")
        file.write("\n--- VIP PRODUCTS (DISCOUNT 10%) ---\n")
        for product, price in vip_products.items():
            file.write(f"{product}: ${price:.2f}\n")
