LINES = [(0,1,2), (3,4,5), (6,7,8), (0,3,6),
         (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
nodes = 0

def winner(b):
    for i, j, k in LINES:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]
    return None

def minimax(b, player):              # X is MAX, O is MIN
    global nodes
    nodes += 1
    w = winner(b)
    if w or " " not in b:            # terminal test
        return {"X": 1, "O": -1, None: 0}[w]
    other = "O" if player == "X" else "X"
    values = [minimax(b[:i] + player + b[i+1:], other)
              for i in range(9) if b[i] == " "]
    return max(values) if player == "X" else min(values)

print("value of the empty board:", minimax(" " * 9, "X"))
print("nodes visited:", nodes)
