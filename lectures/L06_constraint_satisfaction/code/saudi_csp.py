"""The map of Saudi Arabia written as a CSP: X, D and C in Python."""

# 1. VARIABLES (X): one variable per administrative region.
VARIABLES = ["TBK", "JOF", "NBR", "EST", "NJR", "JZN", "ASR",
             "BAH", "MKH", "MDN", "HAL", "QSM", "RYD"]

# 2. DOMAINS (D): the colours one region is allowed to take.
COLORS = ["red", "green", "blue", "yellow"]
DOMAINS = {region: list(COLORS) for region in VARIABLES}

# 3. CONSTRAINTS (C): the 26 borders. Each border is one constraint,
#    and every constraint says the same thing: DIFFERENT colours.
BORDERS = [("ASR", "BAH"), ("ASR", "JZN"), ("ASR", "MKH"), ("ASR", "NJR"),
           ("ASR", "RYD"), ("BAH", "MKH"), ("EST", "NBR"), ("EST", "NJR"),
           ("EST", "RYD"), ("HAL", "JOF"), ("HAL", "MDN"), ("HAL", "NBR"),
           ("HAL", "QSM"), ("HAL", "TBK"), ("JOF", "NBR"), ("JOF", "TBK"),
           ("JZN", "MKH"), ("MDN", "MKH"), ("MDN", "QSM"), ("MDN", "RYD"),
           ("MDN", "TBK"), ("MKH", "RYD"), ("NBR", "QSM"), ("NBR", "RYD"),
           ("NJR", "RYD"), ("QSM", "RYD")]

# For each region, the regions on the other side of its borders.
NEIGHBORS = {r: [b for a, b in BORDERS if a == r]
              + [a for a, b in BORDERS if b == r] for r in VARIABLES}

# An ASSIGNMENT maps a region to its colour. It may be PARTIAL: a
# region with no colour yet is simply not a key of the dictionary.
def consistent(region, colour, assignment):
    """True if region = colour breaks no constraint."""
    for neighbour in NEIGHBORS[region]:
        if assignment.get(neighbour) == colour:
            return False      # this neighbour already has that colour
    return True

if __name__ == "__main__":
    assignment = {"MKH": "red", "QSM": "green"}   # 2 of 13 regions
    print("assignment:", assignment)
    print("RYD = red  ?", consistent("RYD", "red", assignment))
    print("RYD = blue ?", consistent("RYD", "blue", assignment))
    print("TBK = red  ?", consistent("TBK", "red", assignment))
