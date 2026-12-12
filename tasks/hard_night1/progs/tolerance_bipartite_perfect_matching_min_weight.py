import itertools

SPEC = '''
tolerance_bipartite_perfect_matching_min_weight(n, weights, lows, highs)

You are given a bipartite graph with left vertices 0..n-1 and right vertices 0..n-1.
weights[i][j] is the integer weight of edge (i, j). lows[i][j] and highs[i][j] define a tolerance window [lows[i][j], highs[i][j]].
An edge (i, j) is usable iff lows[i][j] <= weights[i][j] <= highs[i][j].
Find a perfect matching: a permutation perm of right vertices such that edge (i, perm[i]) is usable for every left vertex i.
Among all perfect matchings, minimize sum_i weights[i][perm[i]].
Return a list perm of length n where perm[i] is the right vertex matched to left vertex i.
If no perfect matching exists, return None.
If several optimal matchings exist, return the lexicographically smallest perm.

Limits: 1 <= n <= 220. weights, lows, and highs are n by n lists of integers in [-1000000000, 1000000000]. lows[i][j] <= highs[i][j]. The solution must handle the largest sizes in about a second.

Worked example:
n = 2
weights = [[5, 1], [1, 5]]
lows = [[0, 0], [0, 0]]
highs = [[10, 10], [10, 10]]
All edges are usable. The matching [1, 0] has total weight 1 + 1 = 2, while [0, 1] has total weight 5 + 5 = 10. Return [1, 0].
'''

ENTRY = "tolerance_bipartite_perfect_matching_min_weight"

def brute(n, weights, lows, highs):
    best_total = None
    best_perm = None
    for perm in itertools.permutations(range(n)):
        total = 0
        ok = True
        for i, j in enumerate(perm):
            if not (lows[i][j] <= weights[i][j] <= highs[i][j]):
                ok = False
                break
            total += weights[i][j]
        if not ok:
            continue
        if best_total is None or total < best_total:
            best_total = total
            best_perm = list(perm)
    return best_perm

def gen_small(rng):
    cases = [
        (1, [[5]], [[0]], [[10]]),
        (1, [[5]], [[6]], [[10]]),
        (1, [[-7]], [[-10]], [[-7]]),
        (2, [[1, 2], [3, 4]], [[0, 0], [0, 0]], [[10, 10], [10, 10]]),
        (2, [[1, 9], [9, 2]], [[0, 0], [0, 0]], [[10, 10], [10, 10]]),
        (2, [[1, 2], [3, 4]], [[2, 3], [4, 5]], [[3, 4], [5, 6]]),
        (3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[10, 10, 10], [10, 10, 10], [10, 10, 10]]),
        (3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[2, 3, 4], [5, 6, 7], [8, 9, 10]], [[3, 4, 5], [6, 7, 8], [9, 10, 11]]),
        (3, [[1, 1, 9], [1, 1, 9], [9, 9, 1]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[10, 10, 10], [10, 10, 10], [10, 10, 10]]),
        (4, [[1000000000, -1000000000, 0, 0], [0, 0, 1000000000, -1000000000], [0, 1000000000, -1000000000, 0], [-1000000000, 0, 0, 1000000000]], [[-1000000001] * 4 for _ in range(4)], [[1000000001] * 4 for _ in range(4)]),
        (2, [[5, 5], [5, 5]], [[5, 5], [5, 5]], [[5, 5], [5, 5]]),
        (3, [[1, 100, 100], [100, 2, 100], [100, 100, 3]], [[1, 101, 101], [101, 2, 101], [101, 101, 3]], [[1, 102, 102], [102, 2, 102], [102, 102, 3]]),
    ]
    for _ in range(14):
        n = rng.choice([1, 2, 3, 4])
        weights = [[rng.randint(-20, 20) for _ in range(n)] for _ in range(n)]
        lows = []
        highs = []
        for i in range(n):
            row_low = []
            row_high = []
            for j in range(n):
                w = weights[i][j]
                if rng.random() < 0.5:
                    delta = rng.randint(0, 5)
                    row_low.append(w - delta)
                    row_high.append(w + delta)
                else:
                    row_low.append(w + 1)
                    row_high.append(w + 10)
            lows.append(row_low)
            highs.append(row_high)
        cases.append((n, weights, lows, highs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 220
        weights = [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(n)]
        lows = [[0 for _ in range(n)] for _ in range(n)]
        highs = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                w = weights[i][j]
                if i == j:
                    lows[i][j] = w
                    highs[i][j] = w
                elif rng.random() < 0.75:
                    delta = rng.randint(0, 50)
                    lows[i][j] = w - delta
                    highs[i][j] = w + delta
                elif rng.random() < 0.5:
                    lows[i][j] = w - 100
                    highs[i][j] = w - 1
                else:
                    lows[i][j] = w + 1
                    highs[i][j] = w + 100
        cases.append((n, weights, lows, highs))
    return cases
