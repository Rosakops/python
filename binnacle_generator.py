LOG_LIST = ["Sistem beggining", "Conected user", "Red error", "Closed session"]

def generate_binnacle(events):
    """Generates a binnacle from a list of events."""
    with open("log.txt", "w") as archive:
        for event in events:
            archive.write(event + "\n")

generate_binnacle(LOG_LIST)
