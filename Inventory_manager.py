STORE1 = {
    "Apples": 10,
    "Oranges": 5,
    "Bananas": 8,
}

STORE2 = {
    "Apples": 5,
    "Oranges": 10,
    "Grapes": 3,
}

def Inven_merge(Store1, Store2):
    """Merge two inventory dictionaries into one."""
    Inventory = Store1.copy()
    for key, value in Store2.items():
        Inventory[key] = Inventory.get(key, 0) + value
    return Inventory

result = Inven_merge(STORE1, STORE2)
print(result)
