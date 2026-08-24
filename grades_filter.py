NOTES = [85, 90, 38, 92, 23]

def filter_notes(notes):
    """filters notes, adding 5 to those greater than or equal to 60"""
    return [n + 5 for n in notes if n >= 60 ]

filtered = filter_notes(NOTES)
print(filtered)
