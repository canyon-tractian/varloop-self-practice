import itertools

SPEC = '''
poset_budget_lex_linear_extension(n, edges, weights, budgets)

Elements are integers 0, 1, ..., n-1. edges is a list of [u, v] meaning u must appear before v. The edge relation is acyclic. weights is a list of n nonnegative integers. budgets is a list of n nonnegative integers.

For a permutation pi of 0, ..., n-1, let x_k be the xor of weights[pi[0]], ..., weights[pi[k-1]] for k = 1, ..., n. The order is valid iff every edge is respected and x_k <= budgets[k-1] for every k.

Return the lexicographically smallest valid permutation pi, comparing element labels from left to right. If no valid permutation exists, return None.

Limits: 0 <= n <= 3000; edges are acyclic and at most 8000 edges; weights and budgets are nonnegative integers up to 2^64 - 1. A solution must handle the largest inputs in about one second.

Example: n=3, edges=[[0, 1]], weights=[1, 2, 3], budgets=[1, 3, 0]. Valid orders include [0, 1, 2] and [0, 2, 1]; the lexicographically smallest is [0, 1, 2].
'''

ENTRY = "poset_budget_lex_linear_extension"

def brute(n, edges, weights, budgets):
    if n == 0:
        return []
    pos = [0] * n
    for perm in itertools.permutations(range(n)):
        for i, p in enumerate(perm):
            pos[p] = i
        ok = True
        for edge in edges:
            u, v = edge[0], edge[1]
            if pos[u] >= pos[v]:
                ok = False
                break
        if not ok:
            continue
        x = 0
        for k in range(1, n + 1):
            x ^= weights[perm[k - 1]]
            if x > budgets[k - 1]:
                ok = False
                break
        if ok:
            return list(perm)
    return None

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [], [0], [0]),
        (1, [], [5], [4]),
        (1, [], [5], [5]),
        (2, [[0, 1]], [1, 2], [1, 3]),
        (2, [[0, 1]], [1, 2], [0, 3]),
        (2, [], [3, 3], [0, 0]),
        (2, [], [3, 3], [3, 0]),
        (3, [[0, 1]], [1, 2, 3], [1, 3, 0]),
        (3, [], [0, 0, 0], [0, 0, 0]),
        (3, [], [7, 7, 7], [0, 0, 0]),
        (3, [], [7, 7, 7], [7, 0, 0]),
        (4, [[0, 2], [1, 2]], [1, 2, 3, 4], [1, 3, 6, 0]),
        (4, [[0, 1], [1, 2]], [1, 2, 4, 8], [1, 3, 7, 15]),
        (5, [], [1, 2, 4, 8, 16], [1, 3, 7, 15, 31]),
        (5, [], [1, 2, 4, 8, 16], [1, 3, 7, 15, 0]),
        (4, [[0, 1], [2, 3]], [5, 5, 5, 5], [5, 0, 5, 0]),
        (3, [[0, 2], [1, 2]], [9, 9, 9], [9, 0, 9]),
        (4, [], [2, 2, 2, 2], [2, 0, 2, 0]),
        (5, [[0, 4], [1, 4], [2, 4], [3, 4]], [1, 2, 4, 8, 16], [1, 3, 7, 15, 31]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 5)
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.3:
                    edges.append([perm[i], perm[j]])
        weights = [rng.randint(0, 15) for _ in range(n)]
        budgets = [rng.randint(0, 15) for _ in range(n)]
        cases.append((n, edges, weights, budgets))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.0015:
                    edges.append([perm[i], perm[j]])
        weights = [rng.getrandbits(64) for _ in range(n)]
        budgets = [(1 << 64) - 1 for _ in range(n)]
        cases.append((n, edges, weights, budgets))
    return cases
