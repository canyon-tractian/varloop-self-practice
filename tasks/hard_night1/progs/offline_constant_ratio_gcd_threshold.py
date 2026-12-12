import itertools
import math
import random

SPEC = '''
offline_constant_ratio_gcd_threshold

Signature:
    offline_constant_ratio_gcd_threshold(values, threshold, minimum_size, ratio_limit)

Return an integer.

Rules:
- values is a list of positive integers. Its length is at most 3000. Each value is at most 10^9.
- threshold is a positive integer.
- minimum_size is a positive integer.
- ratio_limit is a positive real number at least 1.
- A subset means choosing distinct indices from values. Duplicate values are allowed.
- For a chosen subset S, every unordered pair x, y in S must satisfy gcd(x, y) >= threshold.
- For a chosen subset S, max(S) / min(S) <= ratio_limit.
- Find the minimum size s >= minimum_size of a subset satisfying both conditions. Return s.
- If no such subset exists, return -1.
- If values is empty or minimum_size > len(values), return -1.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
    offline_constant_ratio_gcd_threshold([6, 9, 12, 15], 3, 2, 2)
    returns 2, because the pair (6, 9) has gcd 3 >= 3 and ratio 9 / 6 = 1.5 <= 2.
'''

ENTRY = "offline_constant_ratio_gcd_threshold"


def brute(values, threshold, minimum_size, ratio_limit):
    vals = list(values)
    if not vals:
        return -1
    if minimum_size < 1 or minimum_size > len(vals):
        return -1
    if ratio_limit < 1:
        return -1

    for size in range(minimum_size, len(vals) + 1):
        for indices in itertools.combinations(range(len(vals)), size):
            subset = [vals[i] for i in indices]
            mn = min(subset)
            mx = max(subset)
            if mx > ratio_limit * mn:
                continue
            ok = True
            for x, y in itertools.combinations(subset, 2):
                if math.gcd(x, y) < threshold:
                    ok = False
                    break
            if ok:
                return size
    return -1


def gen_small(rng):
    return [
        ([], 1, 1, 2),
        ([5], 1, 1, 2),
        ([5], 2, 1, 2),
        ([5], 2, 2, 2),
        ([4, 6], 2, 2, 2),
        ([4, 6], 3, 2, 2),
        ([6, 10, 15], 1, 2, 3),
        ([6, 10, 15], 2, 3, 3),
        ([6, 10, 15], 2, 3, 2),
        ([9, 9, 9], 3, 3, 1),
        ([9, 9, 10], 3, 3, 1),
        ([8, 8, 8, 9], 2, 4, 2),
        ([12, 12, 18], 6, 2, 2),
        ([12, 18, 24], 6, 3, 2),
        ([12, 18, 24], 6, 3, 1.9),
        ([7, 14, 21], 7, 3, 4),
        ([7, 14, 21], 8, 2, 4),
        ([2, 4, 8, 16], 2, 4, 8),
        ([2, 4, 8, 16], 2, 4, 7),
        ([1, 1, 1], 1, 3, 1),
        ([1, 2, 3], 1, 3, 10),
        ([100, 200, 300], 50, 2, 3),
        ([100, 200, 300], 50, 3, 2),
        ([6, 12, 18, 24], 6, 2, 4),
        ([6, 12, 18, 24], 13, 2, 4),
        ([30, 60, 90], 30, 3, 3),
        ([30, 60, 90], 30, 3, 2.9),
        ([15, 25, 35], 5, 3, 3),
        ([15, 25, 35], 5, 3, 2),
        ([2, 6, 10, 14], 2, 4, 7),
    ]


def gen_large(rng):
    tuples = []

    n1, t1, m1, r1 = 2500, 6, 200, 250.0
    v1 = [t1 * i for i in range(1, n1 + 1)]
    rng.shuffle(v1)
    tuples.append((v1, t1, m1, r1))

    n2, t2, m2, r2 = 3000, 12, 150, 160.0
    v2 = [t2 * i for i in range(1, n2 + 1)]
    rng.shuffle(v2)
    tuples.append((v2, t2, m2, r2))

    n3, t3, m3, r3 = 2000, 7, 100, 100.0
    v3 = [t3 * i for i in range(1, n3 + 1)]
    rng.shuffle(v3)
    tuples.append((v3, t3, m3, r3))

    return tuples
