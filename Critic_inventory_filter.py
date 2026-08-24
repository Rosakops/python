ACTUAL_STOCK = {
    "Pencils": 5,
    "Notebooks": 25,
    "Erasers": 2,
    "Rulers": 12
}

def filter_stock(inventory):
    """ Filters the stock for products with less than 10 units and adds 50 to the stock."""
    return {prod: values + 50 for prod, values in inventory.items() if values < 10}

filtered = filter_stock(ACTUAL_STOCK)
print(filtered)
