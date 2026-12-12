SPEC = '''
minimum_linear_closure_with_distance_constraints(n: int, edges: list[tuple[int, int, int]], constraints: list[tuple[int, int, int]]) -> int

You are given a directed graph on n vertices. Existing directed edges have nonnegative integer weights. You may add directed edges between distinct vertices, possibly in parallel with existing edges, each with weight exactly 1. After adding edges, compute shortest distances using the usual nonnegative-weight shortest-path semantics.

Every constraint (u, v, limit) requires dist(u, v) <= limit. Return the minimum possible number of added unit-weight edges needed so that all constraints hold. If no choice of added edges can satisfy all constraints, return -1.

Rules:
- Vertices are numbered 0 through n - 1.
- edges contains existing (u, v, w) with 0 <= u, v < n, u != v, and 0 <= w <= 10^9.
- constraints contains (u, v, limit) with 0 <= u, v < n and -10^9 <= limit <= 10^9.
- Added edges have weight exactly 1 and connect distinct vertices.
- Parallel edges are allowed; shortest distance uses the minimum available weight.
- The answer is the minimum count of added edges, or -1 when impossible.
- Input size limits: n <= 60, len(edges) <= 150, len(constraints) <= 180. The solution must handle the largest allowed inputs in about a second.

Worked example:
minimum_linear_closure_with_distance_constraints(3, [(0, 2, 5)], [(0, 2, 1)]) == 1
Reason: without added edges, dist(0, 2) = 5, violating the limit 1. Adding one unit edge (0, 2) makes dist(0, 2) = 1, so the minimum is 1.
'''

ENTRY = "minimum_linear_closure_with_distance_constraints"


def brute(n, edges, constraints):
    from itertools import combinations

    candidates = [(u, v) for u in range(n) for v in range(n) if u != v]

    def feasible(added):
        INF = float("inf")
        dist = [[INF for _ in range(n)] for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0
        for u, v, w in edges:
            if w < dist[u][v]:
                dist[u][v] = w
        for u, v in added:
            if 1 < dist[u][v]:
                dist[u][v] = 1
        for k in range(n):
            for i in range(n):
                if dist[i][k] == INF:
                    continue
                dik = dist[i][k]
                for j in range(n):
                    if dist[k][j] == INF:
                        continue
                    nd = dik + dist[k][j]
                    if nd < dist[i][j]:
                        dist[i][j] = nd
        for u, v, limit in constraints:
            d = dist[u][v]
            if d == INF or d > limit:
                return False
        return True

    for size in range(len(candidates) + 1):
        for combo in combinations(candidates, size):
            if feasible(combo):
                return size
    return -1


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], []),
        (1, [], [(0, 0, 0)]),
        (1, [], [(0, 0, -1)]),
        (2, [], [(0, 1, 1)]),
        (2, [], [(0, 1, 0)]),
        (2, [(0, 1, 5)], [(0, 1, 5)]),
        (2, [(0, 1, 5)], [(0, 1, 4)]),
        (2, [(0, 1, 5)], [(0, 1, 1)]),
        (3, [], [(0, 2, 2)]),
        (3, [(0, 1, 1), (1, 2, 1)], [(0, 2, 2)]),
        (3, [(0, 1, 1), (1, 2, 1)], [(0, 2, 1)]),
        (3, [(0, 2, 10)], [(0, 2, 1)]),
        (3, [(0, 2, 10)], [(0, 2, 10)]),
        (3, [(0, 1, 1), (1, 2, 1), (2, 0, 1)], [(0, 2, 2), (2, 0, 1)]),
        (4, [], [(0, 3, 1)]),
        (4, [], [(0, 3, 2)]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], [(0, 3, 3)]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], [(0, 3, 2)]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], [(0, 3, 1)]),
        (4, [], [(0, 1, 0)]),
        (4, [], [(0, 0, 0)]),
        (4, [], [(0, 0, -1)]),
        (3, [(0, 1, 0), (1, 2, 0)], [(0, 2, 0)]),
        (3, [(0, 1, 0), (1, 2, 0)], [(0, 2, 1)]),
        (2, [(0, 1, 0)], [(0, 1, 0)]),
        (2, [(0, 1, 0)], [(0, 1, -1)]),
        (3, [(0, 1, 2), (1, 2, 2)], [(0, 2, 4)]),
        (3, [(0, 1, 2), (1, 2, 2)], [(0, 2, 3)]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)], [(0, 3, 1), (3, 0, 1)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 4)
        edges = []
        for _ in range(rng.randint(0, 4)):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            edges.append((u, v, rng.choice([0, 1, 2, 5, 10])))
        constraints = []
        for _ in range(rng.randint(0, 5)):
            u = rng.randrange(n)
            v = rng.randrange(n)
            constraints.append((u, v, rng.choice([0, 1, 2, 3, 5, 10])))
        cases.append((n, edges, constraints))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60
        edges = []
        for _ in range(120):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            edges.append((u, v, rng.randint(1, 20)))
        constraints = []
        for _ in range(160):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                limit = 0
            else:
                limit = rng.randint(1, 5)
            constraints.append((u, v, limit))
        cases.append((n, edges, constraints))
    return cases
