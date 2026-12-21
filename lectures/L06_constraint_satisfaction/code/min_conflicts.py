import random

def conflicts(rows, col, row):
    return sum(1 for c, r in enumerate(rows) if c != col and
               (r == row or abs(r - row) == abs(c - col)))

def min_conflicts(n, max_steps=10_000, seed=444):
    rng = random.Random(seed)
    rows = [rng.randrange(n) for _ in range(n)]   # complete, random
    for step in range(max_steps):
        bad = [c for c in range(n) if conflicts(rows, c, rows[c])]
        if not bad:
            return step, rows                     # a solution
        col = rng.choice(bad)              # a conflicted queen
        scores = [conflicts(rows, col, r) for r in range(n)]
        best = min(scores)
        ties = [r for r in range(n) if scores[r] == best]
        rows[col] = rng.choice(ties)
    return None, rows

steps, rows = min_conflicts(50)
print("50-queens solved in", steps, "steps")
