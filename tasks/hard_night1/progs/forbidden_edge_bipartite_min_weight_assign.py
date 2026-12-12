SPEC = '''
Forbidden-edge bipartite minimum-weight assignment.

Signature:
    forbidden_edge_bipartite_min_weight_assign(cost, forbidden)

Input:
    cost: an n x n list of lists of integers. cost[i][j] is the cost of assigning item i to worker j.
    forbidden: an n x n list of lists of booleans. forbidden[i][j] is True exactly when item i may not be assigned to worker j.

Rules:
    Every item must be assigned to exactly one distinct worker.
    No edge marked forbidden may be used.
    Return the minimum possible total cost as an integer.
    If no perfect matching exists, return None.
    If n == 0, return 0.

Input size limits:
    0 <= n <= 300.
    Costs are integers between -10**9 and 10**9 inclusive.
    The solution must handle n = 300 within about one second.

Worked example:
    cost = [[1, 100], [100, 2]]
    forbidden = [[True, False], [False, False]]
    return 200

    Explanation: item 0 cannot use worker 0, so item 0 must use worker 1 at cost 100.
    Then item 1 must use worker 0 at cost 100. Total cost is 200.
'''

ENTRY = "forbidden_edge_bipartite_min_weight_assign"

def brute(cost, forbidden):
    import itertools
    n = len(cost)
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        total = 0
        ok = True
        for i in range(n):
            j = perm[i]
            if forbidden[i][j]:
                ok = False
                break
            total += cost[i][j]
        if ok and (best is None or total < best):
            best = total
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([[7]], [[False]]),
        ([[7]], [[True]]),
        ([[-5]], [[False]]),
        ([[0]], [[False]]),
        ([[1, 2], [3, 4]], [[False, False], [False, False]]),
        ([[5, 1], [2, 3]], [[False, False], [False, False]]),
        ([[1, 100], [100, 2]], [[True, False], [False, False]]),
        ([[1, 2], [3, 4]], [[True, True], [True, True]]),
        ([[2, 1], [1, 2]], [[False, False], [False, False]]),
        ([[4, 1], [1, 4]], [[False, False], [False, False]]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[False, False, False], [False, False, False], [False, False, False]]),
        ([[1, 2], [3, 4]], [[False, True], [True, False]]),
        ([[1, 2], [3, 4]], [[True, False], [True, False]]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[True, False, False], [False, True, False], [False, False, True]]),
        ([[10**9, -10**9], [-10**9, 10**9]], [[False, False], [False, False]]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[True, True, True], [False, False, False], [False, False, False]]),
    ]
    while len(cases) < 27:
        n = rng.randint(0, 4)
        cost = [[rng.randint(-20, 20) for _ in range(n)] for _ in range(n)]
        forbidden = [[rng.random() < 0.25 for _ in range(n)] for _ in range(n)]
        cases.append((cost, forbidden))
    return cases

def gen_large(rng):
    cases = []
    n = 300
    for _ in range(3):
        cost = [[rng.randint(-10**9, 10**9) for _ in range(n)] for _ in range(n)]
        forbidden = [[False for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i != j and rng.random() < 0.18:
                    forbidden[i][j] = True
        cases.append((cost, forbidden))
    return cases
