from saudi_csp import VARIABLES, DOMAINS, consistent

tests = 0

def backtrack(assignment):
    global tests
    if len(assignment) == len(VARIABLES):       # complete?
        return assignment
    var = next(v for v in VARIABLES if v not in assignment)
    for value in DOMAINS[var]:
        tests += 1
        if consistent(var, value, assignment):
            assignment[var] = value              # assign
            result = backtrack(assignment)
            if result is not None:
                return result
            del assignment[var]                  # undo: backtrack
    return None                         # every value failed

solution = backtrack({})
items = [f"{v}={c}" for v, c in solution.items()]
for i in range(0, len(items), 3):
    print(" ".join(items[i:i + 3]))
print("values tested:", tests)
