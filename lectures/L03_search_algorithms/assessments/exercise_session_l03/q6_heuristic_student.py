"""
SE 444 -- Exercise Session, Question 6 (student copy)

A warehouse robot must first PICK UP a package at P and then DELIVER it
at D. The state is (row, col, has_package). Each move (up, down, left,
right) costs 1. Walls '#' cannot be entered. Picking up is automatic when
the robot enters P.
"""

import heapq

GRID = [
    "S...#....",
    ".##.#.##.",
    ".#..P..#.",
    ".#.###.#.",
    "...#D....",
]


def find(ch):
    for r, row in enumerate(GRID):
        c = row.find(ch)
        if c != -1:
            return (r, c)


START, PICKUP, DROP = find("S"), find("P"), find("D")


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def heuristic(state):
    """Admissible estimate of the remaining number of moves."""
    r, c, has_package = state
    # TODO: return an admissible estimate. Use manhattan(), PICKUP, DROP.
    raise NotImplementedError


# ---------------------------------------------------------------------------
# Given to students: successors and A*. Nothing to change below.
# ---------------------------------------------------------------------------

def successors(state):
    r, c, has_package = state
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(GRID) and 0 <= nc < len(GRID[0]) \
                and GRID[nr][nc] != "#":
            yield (nr, nc, has_package or (nr, nc) == PICKUP), 1


def is_goal(state):
    return state[2] and (state[0], state[1]) == DROP


def astar(start, h):
    frontier = [(h(start), start, 0)]
    best_g = {start: 0}
    expanded = 0
    while frontier:
        f, state, g = heapq.heappop(frontier)
        if g != best_g[state]:
            continue
        if is_goal(state):
            return g, expanded
        expanded += 1
        for child, step in successors(state):
            new_g = g + step
            if new_g < best_g.get(child, float("inf")):
                best_g[child] = new_g
                heapq.heappush(frontier, (new_g + h(child), child, new_g))
    return None


if __name__ == "__main__":
    start = (START[0], START[1], False)
    print("h(start)    =", heuristic(start))
    print("h(2,4,True) =", heuristic((2, 4, True)))
    print("A* result (cost, expanded) =", astar(start, heuristic))
