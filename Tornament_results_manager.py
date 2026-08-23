ROUND1 = {
    "Ninja": 150,
    "Faker": 200,
    "Ibai": 50,
}

ROUND2 = {
    "Ninja": 100,
    "Faker": 120,
    "S1mple": 300,
}

def calc_final_score(round1, round2):
    """Calculates the final score by adding the scores from round1 and round2."""
    results = round1.copy()
    for key, value in round2.items():
        results[key] = results.get(key, 0) + value
    return results

final_results = calc_final_score(ROUND1, ROUND2)
print(final_results)
