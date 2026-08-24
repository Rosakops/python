BASE_PRICE = {
    "Bread": 20,
    "Milk": 40,
    "Meat": 120,
    "Cheese": 80,
    "Eggs": 35
}

def adjust_price(price):
    """Adjusts the price of items in the given dictionary by multiplying values below 50 by 1.15."""
    return {item: values * 1.15 for item, values in price.items() if values < 50}

adjusted_price = adjust_price(BASE_PRICE)
print(adjusted_price)
