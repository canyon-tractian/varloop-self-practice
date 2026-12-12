import itertools

SPEC = '''
slope_trick_min_cost_prefix_thresholds(weights, thresholds, slopes, constraints)

Choose a permutation of the n items so that every ordering constraint is satisfied, then minimize the sum of convex prefix-sum penalties.

Arguments:
- weights: list of n integers, 0 <= n <= 5000. Each weight is an integer from 1 to 10^9.
- thresholds: list of m integers, 0 <= m <= 5000. Each threshold is an integer from 0 to 10^9.
- slopes: list of m integers, 0 <= m <= 5000. Each slope is an integer from 0 to 10^9.
- constraints: list of pairs (i, j) of 0-based item indices, 0 <= i, j < n, i != j. The pair (i, j) means item i must appear before item j. The constraints are acyclic. There are at most 20000 constraints.

The penalty of a prefix sum s is:

    penalty(s) = sum(max(0, s - thresholds[k]) * slopes[k] for k in range(m))

For a chosen permutation p of items 0..n-1, let S_k be the sum of weights[p_1], ..., weights[p_k] for k = 1..n. The total penalty is sum(penalty(S_k) for k = 1..n).

Return the minimum possible total penalty as a Python integer. If n == 0, return 0.

The solution must handle the largest allowed sizes in about a second.

Worked example:
    weights = [5, 1]
    thresholds = [4]
    slopes = [1]
    constraints = [(0, 1)]
    return 3

Reason: item 0 (weight 5) must come before item 1 (weight 1). The prefix sums are 5 and 6. penalty(5) = max(0, 5 - 4) * 1 = 1 and penalty(6) = max(0, 6 - 4) * 1 = 2, so the total is 1 + 2 = 3.
'''

ENTRY = "slope_trick_min_cost_prefix_thresholds"

def brute(weights, thresholds, slopes, constraints):
    n = len(weights)
    if n == 0:
        return 0
    best = None
    for p in itertools.permutations(range(n)):
        pos = [0] * n
        for idx, item in enumerate(p):
            pos[item] = idx
        ok = True
        for i, j in constraints:
            if pos[i] >= pos[j]:
                ok = False
                break
        if not ok:
            continue
        s = 0
        total = 0
        for item in p:
            s += weights[item]
            pen = 0
            for t, sl in zip(thresholds, slopes):
                if s > t:
                    pen += (s - t) * sl
            total += pen
        if best is None or total < best:
            best = total
    return best

def gen_small(rng):
    cases = [
        ([], [], [], []),
        ([5], [], [], []),
        ([5], [10], [3], []),
        ([5], [4], [3], []),
        ([5, 1], [4], [1], []),
        ([5, 1], [4], [1], [(0, 1)]),
        ([5, 1], [4], [1], [(1, 0)]),
        ([1, 1, 1], [2], [1], []),
        ([2, 2], [3], [5], []),
        ([10, 10, 10], [15], [2], []),
        ([3, 4, 5], [6, 10], [1, 2], []),
        ([7, 8], [0, 100], [1, 1], [(0, 1)]),
        ([1000, 1], [500], [1], []),
        ([1, 1000], [500], [1], []),
        ([1000, 1000], [1500], [3], []),
        ([4, 4, 4, 4], [8], [2], [(0, 1), (1, 2), (2, 3)]),
        ([9, 1, 8, 2], [5, 10], [1, 1], [(0, 2), (1, 3)]),
        ([6, 6], [0], [7], []),
        ([2, 3, 4, 5, 6], [7, 12], [1, 3], [(0, 4), (1, 3)]),
        ([1, 2, 3], [1, 2, 3], [1, 1, 1], []),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        weights = [rng.randint(1, 20) for _ in range(n)]
        m = rng.randint(0, 3)
        thresholds = [rng.randint(0, 30) for _ in range(m)]
        slopes = [rng.randint(0, 5) for _ in range(m)]
        constraints = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.15:
                    constraints.append((i, j))
        cases.append((weights, thresholds, slopes, constraints))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        m = 5000
        weights = [rng.randint(1, 1000) for _ in range(n)]
        thresholds = [rng.randint(0, 10000) for _ in range(m)]
        slopes = [rng.randint(0, 10) for _ in range(m)]
        constraints = []
        seen = set()
        while len(constraints) < 4000:
            i = rng.randint(0, n - 1)
            j = rng.randint(0, n - 1)
            if i == j:
                continue
            if i > j:
                i, j = j, i
            if (i, j) in seen:
                continue
            seen.add((i, j))
            constraints.append((i, j))
        cases.append((weights, thresholds, slopes, constraints))
    return cases
