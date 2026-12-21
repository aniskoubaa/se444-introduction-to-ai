import math
INF = math.inf
TREE = [[3, 12, 8], [2, 4, 6], [14, 5, 2]]
seen = []                  # leaves really evaluated

def max_value(node, alpha, beta):
    if isinstance(node, int):
        seen.append(node)
        return node
    v = -INF
    for child in node:
        v = max(v, min_value(child, alpha, beta))
        if v >= beta:      # prune
            return v
        alpha = max(alpha, v)
    return v

def min_value(node, alpha, beta):
    if isinstance(node, int):
        seen.append(node)
        return node
    v = INF
    for child in node:
        v = min(v, max_value(child, alpha, beta))
        if v <= alpha:     # prune
            return v
        beta = min(beta, v)
    return v

print("root value:", max_value(TREE, -INF, INF))
print("leaves:", seen, len(seen), "of 9")
