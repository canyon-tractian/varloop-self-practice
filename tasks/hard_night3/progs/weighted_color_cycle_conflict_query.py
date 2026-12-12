SPEC = '''
weighted_color_cycle_conflict_query(n, k, weights, allowed, queries)

Vertices are 0, 1, ..., n-1 on a directed cycle: edge i goes from i to (i + 1) % n.
weights[i] is the weight of edge i -> (i + 1) % n.
There are k colors, numbered 0, 1, ..., k - 1.
allowed[i] is the nonempty list of colors vertex i may use.
A coloring assigns each vertex a color from allowed[i].
An edge conflicts when its two endpoints have the same color; the edge weight is added to the conflict cost.
The task is to find a coloring with minimum total conflict cost.
Each query is a triple (u, v, c). It asks whether there exists a minimum-cost coloring in which vertex u has color c and vertex v has color c. If u == v, this means vertex u has color c.
Return a tuple (minimum_conflict_weight, answers), where answers is a list of booleans in the same order as queries.

Input limits: 1 <= n <= 150000, 1 <= k <= 3, 0 <= weights[i] <= 1000000000, allowed[i] is nonempty, 0 <= len(queries) <= 80. The solution must handle the largest inputs in about one second.

Worked example:
weighted_color_cycle_conflict_query(3, 2, [1, 2, 3], [[0, 1], [0, 1], [0, 1]], [(0, 1, 0), (0, 2, 1)])
returns (1, [True, False]).
'''

ENTRY = "weighted_color_cycle_conflict_query"

def brute(n, k, weights, allowed, queries):
    import itertools
    best = None
    best_colorings = []
    for colors in itertools.product(*allowed):
        weight = 0
        for i in range(n):
            j = (i + 1) % n
            if colors[i] == colors[j]:
                weight += weights[i]
        if best is None or weight < best:
            best = weight
            best_colorings = [colors]
        elif weight == best:
            best_colorings.append(colors)
    answers = []
    for query in queries:
        u, v, c = query
        ok = False
        for colors in best_colorings:
            if colors[u] == c and colors[v] == c:
                ok = True
                break
        answers.append(ok)
    return (best, answers)

def gen_small(rng):
    cases = [
        (1, 1, [7], [[0]], [(0, 0, 0)]),
        (1, 2, [4], [[0, 1]], [(0, 0, 0), (0, 0, 1)]),
        (2, 2, [5, 6], [[0, 1], [0, 1]], [(0, 1, 0), (0, 1, 1)]),
        (2, 1, [9, 9], [[0], [0]], [(0, 1, 0)]),
        (3, 2, [1, 2, 3], [[0, 1], [0, 1], [0, 1]], [(0, 1, 0), (0, 2, 1)]),
        (4, 2, [0, 0, 0, 0], [[0, 1], [0, 1], [0, 1], [0, 1]], [(0, 2, 0), (1, 3, 1)]),
        (5, 3, [2, 1, 2, 1, 2], [[0, 1], [1, 2], [0, 2], [0, 1, 2], [0]], [(0, 4, 0), (1, 3, 1)]),
        (6, 3, [3, 3, 3, 3, 3, 3], [list(range(3)) for _ in range(6)], [(0, 5, 2), (2, 2, 1)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        k = rng.randint(1, 3)
        weights = [rng.randint(0, 4) for _ in range(n)]
        allowed = []
        for _ in range(n):
            if rng.random() < 0.35:
                allowed.append([rng.randint(0, k - 1)])
            else:
                allowed.append(list(range(k)))
        m = rng.randint(0, 4)
        queries = [
            (rng.randint(0, n - 1), rng.randint(0, n - 1), rng.randint(0, k - 1))
            for _ in range(m)
        ]
        cases.append((n, k, weights, allowed, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        k = 3
        weights = [rng.randint(0, 1000000000) for _ in range(n)]
        allowed = [list(range(k)) for _ in range(n)]
        queries = [
            (rng.randint(0, n - 1), rng.randint(0, n - 1), rng.randint(0, k - 1))
            for _ in range(80)
        ]
        cases.append((n, k, weights, allowed, queries))
    return cases
