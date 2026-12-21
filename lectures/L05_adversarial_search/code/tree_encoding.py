# A list is a node. Its items are its children. An int is a leaf (Eval).
TREE = [
    [-1, 0, 0, 0, 1, 1, 1, 1],       # a1: X corner, O's 8 replies
    [1, 1, 1, 1, 2, 2, 2, 2],        # a2: X centre
    [-2, -1, -1, -1, -1, 0, 0, 0],   # a3: X edge
]

values = [min(child) for child in TREE]     # the three MIN nodes
print("MIN values:", values)
print("root value:", max(values))           # the MAX node
