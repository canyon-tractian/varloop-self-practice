import itertools
import random

SPEC = '''minimum_weight_edge_cover_with_capacity(n, edges, lower, upper, cost, capacity)

You are given an undirected simple graph on vertices 0..n-1. edges is a list of [u, v] with 0 <= u < v < n and no duplicate edges. lower and upper are lists of length n of integers with 1 <= lower[v] <= upper[v]. cost and capacity are lists of length len(edges) of integers with cost[e] >= 0 and capacity[e] >= 1.

Choose integer x_e for each edge e, 0 <= x_e <= capacity[e], minimizing sum_e cost[e] * x_e. The chosen multiset must cover every vertex: degree(v) = sum_{e incident to v} x_e satisfies lower[v] <= degree(v) <= upper[v] for every v. In particular, degree(v) >= 1. An edge may be used at most capacity[e] times; a vertex may be overloaded only up to upper[v], and an edge may be overloaded only up to capacity[e]. If no choice satisfies these bounds, return (-1, []). Otherwise return (total_cost, chosen), where chosen is a list of [u, v, x] for every edge with x > 0, sorted by edge index, and total_cost is the minimum sum. Any optimal choice is accepted; ties may be broken arbitrarily.

Input size limits: n <= 200, m <= 400, lower[v], upper[v], capacity[e] <= 3, and cost[e] <= 1000. The solution must handle the largest sizes in about one second.

Worked example: n=2, edges=[[0, 1]], lower=[1, 1], upper=[2, 2], cost=[7], capacity=[1]. Choose x_0 = 1; degree(0) = degree(1) = 1; cost = 7. Return (7, [[0, 1, 1]]).'''

ENTRY = "minimum_weight_edge_cover_with_capacity"

def brute(n, edges, lower, upper, cost, capacity):
    m = len(edges)
    ranges = [range(capacity[e] + 1) for e in range(m)]
    best = None
    best_choice = None
    for xs in itertools.product(*ranges):
        deg = [0] * n
        total = 0
        for e in range(m):
            x = xs[e]
            if x:
                u, v = edges[e]
                deg[u] += x
                deg[v] += x
                total += cost[e] * x
        ok = True
        for v in range(n):
            if deg[v] < lower[v] or deg[v] > upper[v]:
                ok = False
                break
        if not ok:
            continue
        if best is None or total < best:
            best = total
            best_choice = [[edges[e][0], edges[e][1], xs[e]] for e in range(m) if xs[e]]
    if best is None:
        return (-1, [])
    return (best, best_choice)

def gen_small(rng):
    cycle4 = [[0, 1], [1, 2], [2, 3], [3, 0]]
    tuples = [
        (0, [], [], [], [], []),
        (1, [], [1], [1], [], []),
        (2, [[0, 1]], [1, 1], [1, 1], [5], [1]),
        (2, [[0, 1]], [1, 1], [2, 2], [5], [2]),
        (2, [[0, 1]], [2, 2], [2, 2], [5], [2]),
        (3, [[0, 1], [1, 2]], [1, 2, 1], [2, 2, 2], [1, 2], [1, 1]),
        (3, [[0, 1], [1, 2], [0, 2]], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]),
        (4, cycle4, [1, 1, 1, 1], [2, 2, 2, 2], [1, 1, 1, 1], [1, 1, 1, 1]),
        (4, cycle4, [2, 2, 2, 2], [2, 2, 2, 2], [1, 1, 1, 1], [1, 1, 1, 1]),
        (4, cycle4, [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]),
        (4, cycle4, [1, 1, 1, 1], [1, 1, 1, 1], [1, 2, 1, 2], [1, 1, 1, 1]),
        (4, cycle4, [1, 1, 1, 1], [2, 2, 2, 2], [1, 1, 1, 1], [1, 1, 1, 1]),
        (2, [[0, 1]], [1, 1], [1, 1], [0], [1]),
        (3, [[0, 1], [1, 2]], [1, 2, 1], [1, 2, 1], [3, 4], [1, 1]),
        (3, [[0, 1], [1, 2]], [1, 3, 1], [2, 3, 2], [3, 4], [1, 1]),
        (4, [[0, 1], [0, 2], [0, 3]], [3, 1, 1, 1], [3, 1, 1, 1], [1, 2, 3], [1, 1, 1]),
        (4, [[0, 1], [0, 2], [0, 3]], [2, 1, 1, 1], [2, 1, 1, 1], [1, 2, 3], [1, 1, 1]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], [1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [1, 2, 3, 4, 5], [1, 1, 1, 1, 1]),
        (4, [[0, 1], [0, 2], [1, 2], [2, 3]], [1, 1, 2, 1], [2, 2, 2, 2], [2, 1, 1, 2], [1, 1, 1, 1]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 2]], [1, 1, 2, 1, 1], [2, 2, 2, 2, 2], [5, 4, 3, 2, 1, 9], [1, 1, 1, 1, 1, 1]),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.35:
                    edges.append([i, j])
        lower = []
        upper = []
        for _ in range(n):
            l = rng.randint(1, 2)
            u = rng.randint(l, 3)
            lower.append(l)
            upper.append(u)
        cost = [rng.randint(0, 5) for _ in edges]
        capacity = [rng.randint(1, 2) for _ in edges]
        tuples.append((n, edges, lower, upper, cost, capacity))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 200
        edges = []
        seen = set()
        for i in range(n):
            e = (i, (i + 1) % n)
            edges.append([e[0], e[1]])
            seen.add(e)
        target = n + 100
        while len(edges) < target:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            a, b = (u, v) if u < v else (v, u)
            if b - a == 1 or (a == 0 and b == n - 1):
                continue
            e = (a, b)
            if e in seen:
                continue
            seen.add(e)
            edges.append([a, b])
        lower = [1] * n
        upper = [2] * n
        capacity = [1] * len(edges)
        cost = [rng.randint(0, 1000) for _ in edges]
        out.append((n, edges, lower, upper, cost, capacity))
    return out
