import random
import itertools

SPEC = '''
minimum_interval_cover_with_xor_conflicts(targets, intervals)

targets: list of distinct integers, possibly unsorted.
intervals: list of (left, right, weight), where left <= right and weight is a nonnegative integer.
An interval covers a target t iff left <= t <= right.
The endpoint xor of an interval is left ^ right. Two intervals conflict iff their endpoint xors are equal.
Choose a subset of intervals that covers every target, uses no conflicting pair, and minimizes the sum of weights.
Return the minimum total weight as an int, or -1 if no such subset exists.

Limits: len(targets) <= 14, len(intervals) <= 28, the number of distinct endpoint xors is at most 6,
coordinates are nonnegative integers, weights are nonnegative integers up to 1000000.
The largest inputs must be solved in about one second.

Worked example:
targets = [1, 2]
intervals = [(0, 2, 5), (1, 3, 4)]
The first interval has endpoint xor 0 ^ 2 = 2 and the second has 1 ^ 3 = 2, so they conflict.
The second interval covers both targets and has weight 4, so the return value is 4.
'''

ENTRY = "minimum_interval_cover_with_xor_conflicts"


def brute(targets, intervals):
    n = len(intervals)
    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            chosen = [intervals[i] for i in idxs]
            seen = set()
            ok = True
            for l, r, w in chosen:
                e = l ^ r
                if e in seen:
                    ok = False
                    break
                seen.add(e)
            if not ok:
                continue
            ok = True
            for t in targets:
                if not any(l <= t <= r for l, r, w in chosen):
                    ok = False
                    break
            if not ok:
                continue
            weight = sum(w for l, r, w in chosen)
            if best is None or weight < best:
                best = weight
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 10, 5)]),
        ([3], [(0, 5, 7)]),
        ([3], [(0, 2, 7)]),
        ([1, 2], [(0, 2, 5), (1, 3, 4)]),
        ([1, 2], [(0, 2, 5), (1, 3, 4), (0, 3, 10)]),
        ([5], [(5, 5, 9)]),
        ([5], [(4, 6, 9)]),
        ([1, 4], [(0, 4, 10)]),
        ([1, 4], [(0, 2, 3), (3, 4, 4)]),
        ([1, 4], [(0, 2, 3), (3, 4, 4), (0, 4, 100)]),
        ([1, 5], [(0, 2, 3), (4, 6, 4)]),
        ([2], [(0, 3, 0)]),
        ([1, 2], [(0, 2, 5), (0, 2, 5)]),
        ([4, 1], [(0, 4, 6)]),
        ([1000000], [(999999, 1000001, 3)]),
        ([7], [(7, 7, 2)]),
        ([0, 1], [(0, 1, 4)]),
        ([1, 10], [(0, 2, 1), (8, 10, 1)]),
        ([1, 2, 3], [(0, 3, 10), (0, 1, 1), (2, 3, 1)]),
        ([0, 15], [(0, 15, 42)]),
        ([2, 8], [(0, 3, 1), (7, 9, 2), (0, 9, 100)]),
        ([6], [(6, 6, 5), (0, 10, 1)]),
        ([3, 9], [(0, 9, 8), (0, 3, 1), (9, 9, 1)]),
        ([4], [(0, 3, 1), (5, 6, 1)]),
    ]
    for _ in range(20):
        tcount = rng.randint(1, 4)
        targets = sorted(rng.sample(range(6), tcount))
        icount = rng.randint(1, 5)
        intervals = []
        for _ in range(icount):
            l = rng.randint(0, 5)
            r = rng.randint(l, 5)
            w = rng.randint(1, 9)
            intervals.append((l, r, w))
        cases.append((targets, intervals))
    return cases


def gen_large(rng):
    cases = []
    allowed = {0, 1, 2, 3, 4}
    for _ in range(3):
        targets = list(range(14))
        intervals = [(0, 15, 1000)]
        while len(intervals) < 28:
            l = rng.randint(0, 15)
            r = rng.randint(0, 15)
            if l > r:
                l, r = r, l
            if (l ^ r) not in allowed:
                continue
            intervals.append((l, r, rng.randint(1, 100)))
        cases.append((targets, intervals))
    return cases
