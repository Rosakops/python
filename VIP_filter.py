LIST_PRICES = [150, 40, 200, 80, 100]

def filter_prices(prices):
    """filters prices, applying a 20% discount to those greater than or equal to 100"""
    return [p * 0.8 for p in prices if p >= 100]

filtered = filter_prices(LIST_PRICES)
print(filtered)
