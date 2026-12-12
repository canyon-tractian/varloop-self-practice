import itertools
from itertools import combinations

SPEC = '''
quota_constrained_interval_cover_min_cost(intervals, regions, quotas)

intervals: list of tuples (left, right, color, weight), with left <= right,
  color a nonnegative integer, and weight a positive integer.
regions: list of tuples (left, right), with left <= right.
quotas: list of lists, quotas[color][region_index] = nonnegative integer.
An interval covers a region iff interval.left <= region.left and
  interval.right >= region.right.

Choose a set of intervals, each at most once, minimizing the sum of their
weights, such that for every color c and every region j, at least
quotas[c][j] chosen intervals of color c cover region j. Return the minimum
total weight as an integer, or -1 if no such set exists.

Input limits: 1 <= len(intervals) <= 120, 1 <= len(regions) <= 8,
1 <= len(quotas) <= 4, 0 <= quotas[c][j] <= 2, coordinates in [0, 10^9],
weights in [1, 1000]. A good solution handles the largest inputs in about
one second.

Worked example:
intervals = [(0, 10, 0, 5), (0, 10, 1, 7), (2, 8, 0, 3)]
regions = [(3, 7)]
quotas = [[1], [1]]
The color-0 interval (2, 8, 0, 3) covers region (3, 7), and the color-1
interval (0, 10, 1, 7) covers it, so the minimum cost is 3 + 7 = 10.
'''

ENTRY = "quota_constrained_interval_cover_min_cost"


def brute(intervals, regions, quotas):
    n = len(intervals)
    best = None
    for size in range(0, n + 1):
        for idxs in combinations(range(n), size):
            cost = 0
            for i in idxs:
                cost += intervals[i][3]
            ok = True
            for c in range(len(quotas)):
                for j in range(len(regions)):
                    need = quotas[c][j]
                    if need == 0:
                        continue
                    cnt = 0
                    rl, rr = regions[j]
                    for i in idxs:
                        l, r, col, w = intervals[i]
                        if col == c and l <= rl and r >= rr:
                            cnt += 1
                            if cnt >= need:
                                break
                    if cnt < need:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                if best is None or cost < best:
                    best = cost
                # Weights are positive, so once a feasible set of this size is
                # found, larger sizes cannot beat it.
                return best
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [(0, 10)], [[0]]),
        ([], [(0, 10)], [[1]]),
        ([], [], []),
        ([(0, 10, 0, 5)], [(3, 7)], [[1]]),
        ([(0, 10, 0, 5)], [(3, 7)], [[2]]),
        ([(0, 10, 0, 5)], [(3, 7)], [[0]]),
        ([(0, 10, 0, 5)], [(11, 12)], [[1]]),
        ([(0, 10, 0, 5), (0, 10, 0, 9)], [(3, 7)], [[1]]),
        ([(0, 10, 0, 5), (0, 10, 0, 9)], [(3, 7)], [[2]]),
        ([(0, 10, 0, 5), (0, 10, 0, 9)], [(3, 7)], [[3]]),
        ([(0, 10, 0, 5), (0, 10, 1, 7)], [(3, 7)], [[1], [1]]),
        ([(0, 10, 0, 5), (0, 10, 1, 7)], [(3, 7)], [[1], [2]]),
        ([(2, 8, 0, 3), (0, 10, 1, 7)], [(3, 7)], [[1], [1]]),
        ([(3, 7, 0, 4)], [(3, 7)], [[1]]),
        ([(3, 7, 0, 4), (2, 8, 0, 9)], [(3, 7)], [[1]]),
        ([(4, 6, 0, 1)], [(3, 7)], [[1]]),
        ([(0, 10, 0, 1000), (0, 10, 0, 1)], [(3, 7)], [[1]]),
        ([(0, 10, 0, 5), (0, 10, 0, 5)], [(3, 7)], [[1]]),
        ([(0, 10, 0, 5), (0, 10, 0, 5), (0, 10, 0, 5)], [(3, 7)], [[2]]),
        ([(0, 10, 0, 5), (1, 9, 0, 6), (2, 8, 0, 7)], [(3, 7)], [[1]]),
        ([(0, 10, 0, 5), (0, 10, 0, 5)], [(3, 7), (4, 6)], [[1, 1]]),
        ([(0, 10, 0, 5)], [(3, 7), (4, 6)], [[1, 1]]),
        ([(0, 10, 0, 5), (0, 10, 1, 6), (0, 10, 2, 7)], [(3, 7)], [[1], [1], [1]]),
        ([(0, 10, 0, 5), (0, 10, 1, 6)], [(3, 7)], [[1], [1], [1]]),
        ([(5, 5, 0, 2)], [(5, 5)], [[1]]),
        ([(5, 5, 0, 2)], [(4, 6)], [[1]]),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        m = rng.randint(1, 2)
        k = rng.randint(1, 2)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 5)
            intervals.append((l, r, rng.randint(0, k - 1), rng.randint(1, 20)))
        regions = [(rng.randint(0, 8), 0) for _ in range(m)]
        regions = [(a, a + rng.randint(0, 4)) for a, _ in regions]
        quotas = [[rng.randint(0, 1) for _ in range(m)] for _ in range(k)]
        cases.append((intervals, regions, quotas))
    return cases


def gen_large(rng):
    regions = [(j * 10, j * 10 + 5) for j in range(8)]

    def make(quota_value):
        intervals = []
        for c in range(4):
            for j in range(8):
                for k in range(2):
                    intervals.append((j * 10 - 1, j * 10 + 6, c, 10 + c + j + k))
        for i in range(56):
            intervals.append((0, 79, i % 4, 1000 + i))
        quotas = [[quota_value for _ in range(8)] for _ in range(4)]
        return intervals, regions, quotas

    mixed = [[(j + c) % 3 for j in range(8)] for c in range(4)]
    return [
        make(1),
        make(2),
        (make(1)[0], make(1)[1], mixed),
    ]
