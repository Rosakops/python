MORNING = {
    "Capuchino": 15,
    "Espresso": 10,
    "Latte": 5
}

AFTERNOON = {
    "Capuchino": 8,
    "Frappe": 12,
    "Espresso": 5
}

def calculate_earnings(morning, afternoon):
    """Calculates the total earnings for the day by adding morning and afternoon earnings."""
    earning = morning.copy()
    for key, value in afternoon.items():
        earning[key] = earning.get(key, 0) + value
    return earning

day_earnings = calculate_earnings(MORNING, AFTERNOON)
print(day_earnings)
