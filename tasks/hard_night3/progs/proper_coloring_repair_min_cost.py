import random
from itertools import product

SPEC = '''
proper_coloring_repair_min_cost(n, edges, k, allowed, initial, budget)

Restore a proper coloring of a matching graph and a color-use budget, minimizing recolorings.

Rules:
- Vertices are 0..n-1. Edges form a matching: every vertex appears in at most one edge.
- Colors are 1..k.
- Vertex conflict: vertex v may only be assigned a color in allowed[v]; allowed[v] is nonempty.
- Edge conflict: endpoints of an edge must receive different colors.
- Color-use budget: color j (1-based) may be used at most budget[j-1] times.
- A recoloring changes a vertex from initial[v] to a different color.
- Return the minimum number of vertices that must be recolored to obtain a valid coloring.
- If no valid coloring exists, return -1.

Input size limits:
- 0 <= n <= 300, 1 <= k <= 3, m <= floor(n/2).
- allowed[v] is a nonempty subset of {1..k}.
- initial[v] is in {1..k}.
- budget[j] is a nonnegative integer.
- The solution must handle the largest sizes in about a second.

Worked example:
proper_coloring_repair_min_cost(2, [[0, 1]], 2, [[1, 2], [1, 2]], [1, 1], [1, 1])
returns 1, because the only valid colorings are (1, 2) and (2, 1), each differing from [1, 1] in one vertex.
'''

ENTRY = "proper_coloring_repair_min_cost"


def brute(n, edges, k, allowed, initial, budget):
    if n == 0:
        return 0
    best = None
    for coloring in product(*allowed):
        ok = True
        for u, v in edges:
            if coloring[u] == coloring[v]:
                ok = False
                break
        if not ok:
            continue
        counts = [0] * k
        for c in coloring:
            counts[c - 1] += 1
        if any(counts[j] > budget[j] for j in range(k)):
            continue
        cost = sum(1 for i in range(n) if coloring[i] != initial[i])
        if best is None or cost < best:
            best = cost
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (0, [], 1, [], [], [0]),
        (1, [], 1, [[1]], [1], [1]),
        (1, [], 1, [[1]], [1], [0]),
        (2, [[0, 1]], 2, [[1, 2], [1, 2]], [1, 1], [1, 1]),
        (2, [[0, 1]], 2, [[1], [1]], [1, 1], [1, 0]),
        (2, [[0, 1]], 2, [[1, 2], [1, 2]], [1, 2], [1, 1]),
        (3, [[0, 1]], 2, [[1, 2], [1, 2], [1]], [1, 2, 1], [2, 1]),
        (4, [[0, 1], [2, 3]], 2, [[1, 2], [1, 2], [1, 2], [1, 2]], [1, 1, 1, 1], [2, 2]),
        (4, [[0, 1], [2, 3]], 2, [[1, 2], [1, 2], [1, 2], [1, 2]], [1, 2, 1, 2], [1, 1]),
        (5, [[0, 1], [2, 3]], 3, [[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1]], [1, 2, 3, 1, 1], [2, 2, 2]),
        (6, [[0, 1], [2, 3], [4, 5]], 3, [[1, 2], [1, 2], [1, 2], [1, 2], [1, 2], [1, 2]], [1, 1, 1, 1, 1, 1], [3, 3, 0]),
        (6, [[0, 1], [2, 3], [4, 5]], 3, [[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3]], [1, 2, 3, 1, 2, 3], [2, 2, 2]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 5)
        k = rng.randint(1, 3)
        edges = [[i, i + 1] for i in range(0, n - 1, 2)]
        allowed = []
        for _ in range(n):
            size = rng.randint(1, k)
            allowed.append(sorted(rng.sample(list(range(1, k + 1)), size)))
        initial = [rng.randint(1, k) for _ in range(n)]
        budget = [rng.randint(0, 2) for _ in range(k)]
        cases.append((n, edges, k, allowed, initial, budget))
    return cases


def gen_large(rng):
    def matching(n):
        return [[i, i + 1] for i in range(0, n - 1, 2)]

    def all_allowed(n, k):
        return [list(range(1, k + 1)) for _ in range(n)]

    return [
        (300, matching(300), 3, all_allowed(300, 3), [1] * 300, [100, 100, 100]),
        (250, matching(250), 3, all_allowed(250, 3), [2] * 250, [84, 83, 83]),
        (180, matching(180), 3, all_allowed(180, 3), [3] * 180, [60, 60, 60]),
    ]
