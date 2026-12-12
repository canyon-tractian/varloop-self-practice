import random

SPEC = '''
minimum_weight_path_with_color_budgets(n, edges, s, t, color_budgets)

You are given a directed acyclic graph with n nodes numbered 0 through n - 1.
edges is a list of (u, v, color, cost) tuples, where 0 <= u < v < n, color is an
integer or string, and cost is a positive integer.
s and t are valid node indices.
color_budgets is a dict mapping color to a nonnegative integer budget.
A color absent from color_budgets has budget 0.

Find an s-t path whose total cost is minimum, subject to: for every color, the
number of path edges of that color is at most the color's budget.
Return the path as a list of node indices, including s and t.
If several minimum-cost feasible paths exist, return the lexicographically
smallest node-index list.
If no feasible s-t path exists, return None.

Input size limits: n <= 2000, len(edges) <= 6000, at most 3 distinct colors,
each budget <= 2, costs <= 10**9. The graph is always a DAG.
A solution must handle the largest inputs in about one second.

Worked example:
minimum_weight_path_with_color_budgets(
    4,
    [(0, 1, 'a', 2), (1, 2, 'b', 3), (2, 3, 'a', 1)],
    0,
    3,
    {'a': 2, 'b': 1}
)
returns [0, 1, 2, 3], because the path costs 2 + 3 + 1 = 6 and uses color 'a'
twice and color 'b' once, within budget.
'''

ENTRY = "minimum_weight_path_with_color_budgets"


def brute(n, edges, s, t, color_budgets):
    adj = [[] for _ in range(n)]
    for u, v, color, cost in edges:
        adj[u].append((v, color, cost))

    used = {}
    path = [s]
    best = [None, None]

    def dfs(u, cost):
        if u == t:
            candidate = (cost, list(path))
            if best[0] is None or candidate < (best[0], best[1]):
                best[0] = cost
                best[1] = list(path)
            return
        for v, color, w in adj[u]:
            budget = color_budgets.get(color, 0)
            if used.get(color, 0) + 1 > budget:
                continue
            used[color] = used.get(color, 0) + 1
            path.append(v)
            dfs(v, cost + w)
            path.pop()
            used[color] -= 1

    dfs(s, 0)
    return best[1]


def gen_small(rng):
    cases = [
        (1, [], 0, 0, {}),
        (2, [], 0, 1, {}),
        (2, [(0, 1, 0, 5)], 0, 1, {0: 0}),
        (2, [(0, 1, 0, 5)], 0, 1, {0: 1}),
        (3, [(0, 1, 0, 1), (1, 2, 0, 1)], 0, 2, {0: 1}),
        (3, [(0, 1, 0, 1), (1, 2, 0, 1)], 0, 2, {0: 2}),
        (4, [(0, 1, 0, 1), (0, 2, 0, 1), (1, 3, 0, 1), (2, 3, 0, 1)], 0, 3, {0: 2}),
        (2, [(0, 1, 0, 10 ** 9)], 0, 1, {0: 1}),
        (2, [(0, 1, 1, 3)], 0, 1, {0: 5}),
        (4, [(0, 1, 'a', 2), (1, 2, 'b', 3), (2, 3, 'a', 1)], 0, 3, {'a': 1, 'b': 1}),
        (4, [(0, 1, 'a', 2), (1, 2, 'b', 3), (2, 3, 'a', 1)], 0, 3, {'a': 2, 'b': 1}),
        (3, [(0, 1, 0, 4), (0, 2, 1, 4), (1, 2, 1, 1)], 0, 2, {0: 1, 1: 1}),
        (3, [(0, 1, 0, 4), (0, 2, 1, 4), (1, 2, 1, 1)], 0, 2, {0: 0, 1: 1}),
        (5, [(0, 1, 0, 1), (1, 2, 0, 1), (2, 3, 0, 1), (3, 4, 0, 1)], 0, 4, {0: 3}),
    ]
    for _ in range(13):
        n = rng.randint(1, 5)
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edges.append((u, v, rng.choice([0, 1, 2]), rng.randint(1, 20)))
        budgets = {c: rng.randint(0, 2) for c in [0, 1, 2]}
        cases.append((n, edges, 0, n - 1, budgets))
    return cases


def gen_large(rng):
    cases = []

    n = 2000
    s, t = 0, n - 1
    colors = [0, 1, 2]
    budgets = {0: 2, 1: 2, 2: 2}
    edges = [(0, 500, 0, 10), (500, 1000, 1, 10), (1000, 1500, 2, 10), (1500, 1999, 0, 10)]
    pairs = set((u, v) for u, v, _, _ in edges)
    while len(edges) < 6000:
        u = rng.randrange(n - 1)
        v = rng.randrange(u + 1, n)
        if (u, v) in pairs:
            continue
        edges.append((u, v, rng.choice(colors), rng.randint(1, 100)))
        pairs.add((u, v))
    cases.append((n, edges, s, t, budgets))

    n = 2000
    s, t = 0, n - 1
    colors = [0, 1]
    budgets = {0: 1, 1: 2}
    edges = [(0, 700, 0, 5), (700, 1400, 1, 5), (1400, 1999, 1, 5)]
    pairs = set((u, v) for u, v, _, _ in edges)
    while len(edges) < 6000:
        u = rng.randrange(n - 1)
        v = rng.randrange(u + 1, n)
        if (u, v) in pairs:
            continue
        edges.append((u, v, rng.choice(colors), rng.randint(1, 100)))
        pairs.add((u, v))
    cases.append((n, edges, s, t, budgets))

    n = 2000
    s, t = 0, n - 1
    colors = [0, 1, 2]
    budgets = {0: 2, 1: 0, 2: 1}
    edges = [(0, 1000, 0, 7), (1000, 1999, 2, 7)]
    pairs = set((u, v) for u, v, _, _ in edges)
    while len(edges) < 6000:
        u = rng.randrange(n - 1)
        v = rng.randrange(u + 1, n)
        if (u, v) in pairs:
            continue
        edges.append((u, v, rng.choice(colors), rng.randint(1, 100)))
        pairs.add((u, v))
    cases.append((n, edges, s, t, budgets))

    return cases
