import functools
import random

SPEC = '''
minimum_xor_label_cover_by_chain_compatible_ranges(n, a, required)

You are given n positions 1..n, a list a of n nonnegative integers, and a list required of distinct positions that must be covered.

A range is a pair (l, r) with 1 <= l <= r <= n. Its xor label is the bitwise xor of a[l-1:r]. Its weight is r - l + 1.

A set S of ranges is chain-compatible iff, after sorting S by (l, r), the xor labels of the sorted ranges are nondecreasing:
label(s_1) <= label(s_2) <= ... <= label(s_k).

S covers required iff every position in required lies in at least one range of S.

Return the minimum total weight of a chain-compatible set S that covers required. Return -1 if no such set exists.

Input limits: 0 <= n <= 50; 0 <= a[i] < 2**31; required is a subset of {1, ..., n}. The solution must handle n = 50 in about a second.

Worked example:
minimum_xor_label_cover_by_chain_compatible_ranges(3, [1, 2, 3], [1, 3])
returns 2, using ranges (1, 1) and (3, 3): labels 1 and 3 are nondecreasing and both required positions are covered.
'''

ENTRY = "minimum_xor_label_cover_by_chain_compatible_ranges"

def brute(n, a, required):
    ranges = [(l, r) for l in range(1, n + 1) for r in range(l, n + 1)]
    req = set(required)
    best = None
    for mask in range(1, 1 << len(ranges)):
        chosen = [ranges[i] for i in range(len(ranges)) if (mask >> i) & 1]
        covered = [False] * (n + 1)
        for l, r in chosen:
            for i in range(l, r + 1):
                covered[i] = True
        if not all(covered[i] for i in req):
            continue
        chosen_sorted = sorted(chosen, key=lambda x: (x[0], x[1]))
        labels = [functools.reduce(lambda x, y: x ^ y, a[l - 1:r], 0) for l, r in chosen_sorted]
        if all(labels[i] <= labels[i + 1] for i in range(len(labels) - 1)):
            weight = sum(r - l + 1 for l, r in chosen)
            if best is None or weight < best:
                best = weight
    return -1 if best is None else best

def gen_small(rng):
    tuples = [
        (0, [], []),
        (1, [5], [1]),
        (1, [0], [1]),
        (2, [1, 1], [1, 2]),
        (2, [3, 5], [1]),
        (3, [1, 2, 3], [1, 2, 3]),
        (3, [7, 7, 7], [1, 3]),
        (4, [1, 2, 4, 8], [1, 4]),
        (5, [1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        (5, [0, 0, 0, 0, 0], [1, 5]),
        (5, [15, 15, 15, 15, 15], [2, 4]),
        (5, [9, 3, 12, 5, 7], [1, 5]),
        (4, [2, 2, 2, 2], [1, 2, 3, 4]),
        (3, [8, 8, 1], [1, 2, 3]),
        (2, [6, 3], [1, 2]),
        (5, [1, 1, 2, 2, 4], [1, 3, 5]),
        (5, [10, 20, 30, 40, 50], [2, 4]),
        (5, [1, 2, 4, 8, 16], [1, 2, 3, 4, 5]),
        (5, [5, 5, 5, 5, 5], [1, 2, 3, 4, 5]),
        (5, [0, 1, 0, 1, 0], [2, 4]),
        (5, [255, 255, 255, 255, 255], [1, 5]),
        (5, [1, 3, 5, 7, 9], [1, 3, 5, 7, 9]),
        (5, [2, 4, 6, 8, 10], [2, 4, 6, 8, 10]),
        (5, [1, 1, 1, 1, 1], [1, 2, 3, 4, 5]),
        (5, [4, 4, 4, 4, 4], [1, 5]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        required = sorted(rng.sample(range(1, n + 1), rng.randint(0, n))) if n > 0 else []
        tuples.append((n, a, required))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 50
        a = sorted(rng.randint(1, 2 ** 31 - 1) for _ in range(n))
        required = sorted(rng.sample(range(1, n + 1), rng.randint(1, n)))
        out.append((n, a, required))
    return out
