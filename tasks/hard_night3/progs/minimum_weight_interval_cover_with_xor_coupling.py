import random

SPEC = '''
minimum_weight_interval_cover_with_xor_coupling

Signature:
    minimum_weight_interval_cover_with_xor_coupling(points, intervals) -> int

Input:
    points: a list of distinct integers, sorted in increasing order.
    intervals: a list of tuples (l, r, w, x), where l <= r, w is a nonnegative integer weight, and x is a nonnegative integer xor label.

Select a subset S of intervals. The selected intervals must cover every point p in points: for each p there must be some (l, r, w, x) in S with l <= p <= r.

Xor coupling rule:
    For any two distinct selected intervals i and j, if x_i XOR x_j != 0, then the intervals must overlap, i.e. max(l_i, l_j) <= min(r_i, r_j).
    If x_i XOR x_j == 0, the intervals may be disjoint or overlapping.

Return:
    The minimum sum of w over all selected intervals, or -1 if no subset satisfies the rules.
    If points is empty, the empty selection is valid and the answer is 0.

Limits:
    1 <= len(points) <= 24
    0 <= len(intervals) <= 36
    0 <= w <= 10^9
    0 <= x < 2^31
    The largest allowed cases must be solvable in about a second.

Worked example:
    points = [1, 2, 3, 4]
    intervals = [(1, 2, 5, 1), (3, 4, 5, 2), (1, 4, 100, 0)]
    The two small intervals are disjoint and have different labels, so they cannot both be selected.
    The full interval covers all points and costs 100.
    Return 100.
'''

ENTRY = "minimum_weight_interval_cover_with_xor_coupling"


def brute(points, intervals):
    points = list(points)
    intervals = list(intervals)
    n = len(intervals)
    best = None
    for mask in range(0, 1 << n):
        chosen = [intervals[i] for i in range(n) if (mask >> i) & 1]
        ok = True
        for p in points:
            if not any(l <= p <= r for l, r, w, x in chosen):
                ok = False
                break
        if not ok:
            continue
        for i in range(len(chosen)):
            li, ri, wi, xi = chosen[i]
            for j in range(i + 1, len(chosen)):
                lj, rj, wj, xj = chosen[j]
                if (xi ^ xj) != 0 and max(li, lj) > min(ri, rj):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        total = sum(iv[2] for iv in chosen)
        if best is None or total < best:
            best = total
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], []),
        ([10], []),
        ([10], [(10, 10, 7, 0)]),
        ([1, 2, 3], [(1, 3, 9, 5)]),
        ([1, 2, 3], [(1, 2, 4, 1), (2, 3, 4, 1)]),
        ([1, 2, 3], [(1, 2, 4, 1), (2, 3, 4, 2)]),
        ([1, 2, 3], [(1, 2, 4, 1), (3, 3, 4, 2)]),
        ([1, 2, 3], [(1, 2, 4, 1), (2, 3, 4, 1), (1, 3, 100, 9)]),
        ([1, 2, 3, 4], [(1, 4, 20, 0), (1, 2, 5, 1), (3, 4, 5, 1)]),
        ([1, 2, 3, 4], [(1, 2, 5, 1), (3, 4, 5, 2)]),
        ([1, 2, 3, 4], [(1, 2, 5, 1), (3, 4, 5, 1)]),
        ([1, 2, 3, 4], [(1, 2, 5, 1), (2, 3, 5, 2), (3, 4, 5, 1)]),
        ([1, 2, 3, 4], [(1, 2, 5, 1), (2, 3, 5, 2), (3, 4, 5, 2)]),
        ([1, 2, 3, 4], [(1, 2, 1, 2), (3, 4, 1, 2), (1, 4, 100, 1)]),
        ([1, 2, 3, 4], [(1, 2, 1, 1), (2, 3, 1, 2), (3, 4, 1, 3)]),
        ([1, 2, 3, 4], [(1, 2, 1, 1), (2, 3, 1, 2), (3, 4, 1, 1)]),
        ([1, 2, 3, 4], [(1, 2, 1, 1), (2, 3, 1, 2), (3, 4, 1, 2)]),
        ([1, 2], [(1, 2, 0, 15)]),
        ([10, 20, 30], [(10, 20, 5, 1), (20, 30, 5, 1)]),
        ([1, 2, 3, 4], [(1, 4, 3, 7), (1, 4, 3, 7)]),
        ([1, 2, 3, 4], [(1, 2, 2, 3), (2, 3, 2, 3), (3, 4, 2, 3)]),
        ([1, 2, 3, 4], [(1, 2, 2, 3), (2, 3, 2, 4), (3, 4, 2, 5)]),
    ]
    for _ in range(20):
        m = rng.randint(1, 4)
        points = list(range(1, m + 1))
        intervals = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(1, m)
            r = rng.randint(l, m)
            w = rng.randint(0, 5)
            x = rng.randint(0, 3)
            intervals.append((l, r, w, x))
        cases.append((points, intervals))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        points = list(range(1, 25))
        intervals = [(1, 24, 10 ** 6, rng.randint(0, 2 ** 31 - 1))]
        for _ in range(35):
            l = rng.randint(1, 24)
            r = rng.randint(l, 24)
            w = rng.randint(1, 10 ** 9)
            x = rng.randint(0, 2 ** 31 - 1)
            intervals.append((l, r, w, x))
        cases.append((points, intervals))
    return cases
