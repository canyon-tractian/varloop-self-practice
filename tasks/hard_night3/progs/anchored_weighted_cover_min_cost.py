import random
import itertools

SPEC = '''
anchored_weighted_cover_min_cost(candidates, demands, parity_bound)

candidates is a list of [point, weight] pairs. point is a distinct integer coordinate; weight is a nonnegative integer. The parity of a point is point % 2 (1 for odd integers, 0 for even integers). demands is a list of [left, right] inclusive integer intervals with left <= right. parity_bound is a nonnegative integer.

Choose a subset of candidate indices. Every demand interval must contain at least two chosen points. The number of chosen points with odd parity must be at most parity_bound. Minimize the sum of chosen weights. Return a tuple (minimum_weight, chosen_indices), where chosen_indices are 0-based indices into candidates, sorted ascending. If several subsets attain the minimum weight, return the lexicographically smallest sorted index list. If no subset satisfies the constraints, return None.

Input limits: 0 <= len(candidates) <= 80, 0 <= len(demands) <= 10, 0 <= parity_bound <= 4, coordinates and demand endpoints are integers between -1000000 and 1000000, weights are integers between 0 and 1000. The solution must handle the largest sizes in about one second.

Worked example: candidates = [[1, 5], [2, 7], [3, 4]], demands = [[1, 3]], parity_bound = 1. The valid minimum is choosing candidates 2 and 3 (0-based indices 1 and 2), weight 7 + 4 = 11, with one odd point. Return (11, [1, 2]).
'''

ENTRY = "anchored_weighted_cover_min_cost"


def brute(candidates, demands, parity_bound):
    n = len(candidates)
    best = None
    for size in range(n + 1):
        for indices in itertools.combinations(range(n), size):
            odd_count = 0
            weight = 0
            for i in indices:
                p, w = candidates[i]
                weight += w
                if p % 2 == 1:
                    odd_count += 1
            if odd_count > parity_bound:
                continue
            ok = True
            for interval in demands:
                left, right = interval
                count = 0
                for i in indices:
                    p = candidates[i][0]
                    if left <= p <= right:
                        count += 1
                if count < 2:
                    ok = False
                    break
            if not ok:
                continue
            candidate = (weight, indices)
            if best is None or candidate < best:
                best = candidate
    if best is None:
        return None
    return (best[0], list(best[1]))


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [[1, 2]], 0),
        ([[5, 10]], [], 0),
        ([[5, 10]], [[5, 5]], 0),
        ([[5, 10]], [[4, 6]], 0),
        ([[1, 5], [2, 7]], [[1, 2]], 0),
        ([[1, 5], [2, 7]], [[1, 2]], 1),
        ([[1, 5], [2, 7]], [[1, 2]], 0),
        ([[1, 100], [2, 1], [3, 1]], [[1, 3]], 0),
        ([[1, 100], [2, 1], [3, 1]], [[1, 3]], 1),
        ([[1, 5], [2, 5], [3, 5]], [[1, 3]], 2),
        ([[1, 0], [2, 0]], [[1, 2]], 0),
        ([[1, 5], [2, 5]], [[1, 1]], 2),
        ([[1, 5], [2, 5], [3, 5], [4, 5]], [[1, 2], [3, 4]], 0),
        ([[-3, 5], [-2, 5], [-1, 5]], [[-3, -1]], 1),
        ([[1000000, 1], [1000001, 1]], [[1000000, 1000001]], 1),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [[1, 4], [2, 3]], 2),
        ([[1, 2], [2, 2], [3, 2], [4, 2]], [[1, 2], [3, 4]], 1),
    ]
    for _ in range(15):
        n = rng.randint(0, 5)
        points = rng.sample(range(-5, 6), n)
        candidates = [[p, rng.randint(0, 20)] for p in points]
        demands = []
        for _ in range(rng.randint(0, 3)):
            left = rng.randint(-5, 5)
            right = left + rng.randint(0, 3)
            demands.append([left, right])
        cases.append((candidates, demands, rng.randint(0, 2)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        candidates = [[i + 1, rng.randint(1, 1000)] for i in range(n)]
        demands = []
        for _ in range(10):
            right = rng.randint(2, n)
            demands.append([1, right])
        cases.append((candidates, demands, 4))
    return cases
