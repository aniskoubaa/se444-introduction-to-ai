"""
SE 444 -- Exercise Session, Question 5 (student copy)

One graph-search loop. The only part that changes between BFS, DFS and A*
is how a node is put into the frontier and how the next node is selected.
"""

import heapq
from collections import deque

INF = float("inf")

GRAPH = {
    "S": [("A", 3), ("B", 1)],
    "A": [("G", 8)],
    "B": [("C", 1), ("D", 2)],
    "C": [("G", 2)],
    "D": [("G", 4)],
    "G": [],
}

H = {"S": 3, "A": 6, "B": 3, "C": 2, "D": 3, "G": 0}


def new_frontier(mode):
    return deque() if mode == "BFS" else []


def push(frontier, mode, state, g):
    if mode in ("BFS", "DFS"):
        frontier.append((state, g))
    elif mode == "ASTAR":
        # TODO 3a: order the heap by f = g + h; the state breaks ties
        ____________________________________________


def select(frontier, mode):
    if mode == "BFS":
        # TODO 1: FIFO -- remove the OLDEST node
        state, g = ______________________
    elif mode == "DFS":
        # TODO 2: LIFO -- remove the NEWEST node
        state, g = ______________________
    elif mode == "ASTAR":
        # TODO 3b: remove the node with the SMALLEST f
        f, state, g = ___________________
    return state, g


def reconstruct(parent, goal):
    path = []
    while goal is not None:
        path.append(goal)
        goal = parent[goal]
    return path[::-1]


def search(graph, start, goal, mode):
    frontier = new_frontier(mode)
    best_g = {start: 0}
    parent = {start: None}
    push(frontier, mode, start, 0)
    popped = []

    while frontier:
        state, g = select(frontier, mode)
        if mode == "ASTAR" and g != best_g[state]:
            continue                                   # stale heap entry
        popped.append(state)
        if state == goal:                              # goal test on pop
            return reconstruct(parent, goal), g, popped
        for child, step in graph[state]:               # alphabetical order
            new_g = g + step
            if mode == "ASTAR":
                admit = new_g < best_g.get(child, INF)
            else:
                admit = child not in best_g
            if admit:
                best_g[child] = new_g
                parent[child] = state
                push(frontier, mode, child, new_g)
    return None


if __name__ == "__main__":
    for mode in ("BFS", "DFS", "ASTAR"):
        path, cost, popped = search(GRAPH, "S", "G", mode)
        print(f"{mode:<6} path={'-'.join(path):<8} cost={cost:<3} "
              f"popped={', '.join(popped)}")
