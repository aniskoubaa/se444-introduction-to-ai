TREE = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]   # leaf = utility

def max_value(node):
    if isinstance(node, int):        # Is-Terminal?
        return node                  # Utility
    v = float("-inf")
    for child in node:               # each action a
        v = max(v, min_value(child))
    return v

def min_value(node):
    if isinstance(node, int):
        return node
    v = float("inf")
    for child in node:
        v = min(v, max_value(child))
    return v

values = [min_value(child) for child in TREE]
best = values.index(max(values)) + 1
print("MIN values:", values)
print("MAX plays a%d, value %d" % (best, max(values)))
