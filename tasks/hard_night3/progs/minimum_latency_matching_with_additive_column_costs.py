import itertools

SPEC = '''
minimum_latency_matching_with_additive_column_costs(n, cost, column_cost, forbidden, forbidden_weight)

Find a minimum-cost perfect matching on an n by n matrix after per-column additive transforms and forbidden-pair weights.

Arguments:
- n: nonnegative integer, at most 250.
- cost: n by n list of integers.
- column_cost: list of n integers.
- forbidden: list of 0-based [i, j] pairs. Duplicates are ignored.
- forbidden_weight: integer weight added when a forbidden pair is matched.

Cost of matching row i to column j:
cost[i][j] + column_cost[j] + (forbidden_weight if [i, j] is in forbidden else 0)

A perfect matching assigns every row i in [0, n) exactly one column j in [0, n), and every column is used exactly once.

Return exactly:
(total_cost, matching)

where total_cost is an integer and matching is a list of n lists [i, j], one for each row i in increasing row order, with the j values forming a permutation of [0, n). For n = 0, return (0, []).

Input size limits: n <= 250, so the largest instances have 250 by 250 cost matrices. A correct solution must handle the largest instances in about one second.

Worked example:
n = 2
cost = [[1, 2], [3, 4]]
column_cost = [10, 20]
forbidden = [[0, 1]]
forbidden_weight = 100

Costs:
row 0 col 0: 1 + 10 = 11
row 0 col 1: 2 + 20 + 100 = 122
row 1 col 0: 3 + 10 = 13
row 1 col 1: 4 + 20 = 24

The matching [[0, 0], [1, 1]] costs 11 + 24 = 35.
The matching [[0, 1], [1, 0]] costs 122 + 13 = 135.

Return (35, [[0, 0], [1, 1]]).
'''

ENTRY = "minimum_latency_matching_with_additive_column_costs"

def brute(n, cost, column_cost, forbidden, forbidden_weight):
    forbidden_set = {(int(p[0]), int(p[1])) for p in forbidden}
    best_cost = None
    best_matching = None
    for perm in itertools.permutations(range(n)):
        total = 0
        matching = []
        for i in range(n):
            j = perm[i]
            total += cost[i][j] + column_cost[j]
            if (i, j) in forbidden_set:
                total += forbidden_weight
            matching.append([i, j])
        if best_cost is None or total < best_cost:
            best_cost = total
            best_matching = matching
    if n == 0:
        return (0, [])
    return (best_cost, best_matching)

def gen_small(rng):
    cases = [
        (0, [], [], [], 0),
        (1, [[5]], [7], [], 3),
        (2, [[1, 2], [3, 4]], [10, 20], [[0, 1]], 100),
        (2, [[0, 0], [0, 0]], [0, 0], [], 0),
        (2, [[5, 1], [1, 5]], [0, 0], [], 0),
        (2, [[10**9, -10**9], [-10**9, 10**9]], [10**9, -10**9], [[0, 1]], 10**9),
        (3, [[2, 9, 4], [6, 1, 3], [5, 8, 7]], [1, 2, 3], [[0, 1], [1, 2]], 10),
        (4, [[1, 2, 3, 4], [4, 3, 2, 1], [5, 6, 7, 8], [8, 7, 6, 5]], [0, 0, 0, 0], [[0, 0], [1, 1], [2, 2], [3, 3]], 100),
        (3, [[7, 7, 7], [7, 7, 7], [7, 7, 7]], [3, 1, 2], [[0, 0], [1, 1], [2, 2]], 0),
        (4, [[9, 8, 7, 6], [6, 7, 8, 9], [1, 2, 3, 4], [4, 3, 2, 1]], [5, 5, 5, 5], [[0, 3], [1, 2], [2, 1], [3, 0]], 50),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 4)
        cost = [[rng.randint(-20, 20) for _ in range(n)] for _ in range(n)]
        column_cost = [rng.randint(-10, 10) for _ in range(n)]
        forbidden = []
        for i in range(n):
            for j in range(n):
                if rng.random() < 0.15:
                    forbidden.append([i, j])
        forbidden_weight = rng.randint(0, 50)
        cases.append((n, cost, column_cost, forbidden, forbidden_weight))
    return cases

def gen_large(rng):
    cases = []
    forbidden_counts = [0, 80, 200]
    forbidden_weights = [0, 150, 1000]
    for variant in range(3):
        n = 250
        cost = [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(n)]
        column_cost = [rng.randint(-200, 200) for _ in range(n)]
        forbidden = []
        seen = set()
        while len(forbidden) < forbidden_counts[variant]:
            i = rng.randrange(n)
            j = rng.randrange(n)
            if (i, j) not in seen:
                seen.add((i, j))
                forbidden.append([i, j])
        cases.append((n, cost, column_cost, forbidden, forbidden_weights[variant]))
    return cases
