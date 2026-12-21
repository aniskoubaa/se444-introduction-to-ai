from saudi_csp import VARIABLES, NEIGHBORS, COLORS

def revise(D, x, y):              # drop values of x with no support in y
    removed = [vx for vx in D[x] if all(vx == vy for vy in D[y])]
    D[x] = [v for v in D[x] if v not in removed]
    return removed

def ac3(D):
    queue = [(x, y) for x in VARIABLES for y in NEIGHBORS[x]]
    while queue:
        x, y = queue.pop(0)
        if revise(D, x, y):
            short = "".join(c[0].upper() for c in D[x])
            print(f"{x}->{y}: D({x}) = {{{short}}}")
            if not D[x]:
                return False                     # empty domain
            queue += [(z, x) for z in NEIGHBORS[x] if z != y]
    return True
# the trace up to HAL = blue; QSM and RYD are still free
done = dict(TBK="red", JOF="green", NBR="red", EST="green",
            NJR="red", JZN="red", ASR="green", BAH="red",
            MKH="blue", MDN="green", HAL="blue")
D = {x: [done[x]] if x in done else list(COLORS) for x in VARIABLES}
print("arc consistent:", ac3(D))
