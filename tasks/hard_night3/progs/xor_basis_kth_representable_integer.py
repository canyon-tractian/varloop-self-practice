import random

SPEC = '''xor_basis_kth_representable_integer(a, k):
Given m machine-bit integers a[0], ..., a[m-1], find the kth smallest nonnegative integer that can be expressed as the bitwise xor of some subset of the a[i]. Subsets may be empty, so 0 is always representable. Return that integer.

Rules:
- a is a list of m integers, 0 <= m <= 60.
- Each a[i] is a 64-bit unsigned integer: 0 <= a[i] < 2^64.
- k is a positive integer and is valid: 1 <= k <= number of distinct xor values obtainable from subsets of a.
- Return a nonnegative integer.
- Duplicate values in a are allowed.
- Input size limits: m up to 60 and k up to 2^60; the three largest test cases must finish in about one second total.

Worked example: xor_basis_kth_representable_integer([1, 2, 3], 3) == 2, because the distinct xor values are {0, 1, 2, 3}.'''

ENTRY = "xor_basis_kth_representable_integer"

def brute(a, k):
    values = set()
    n = len(a)
    for mask in range(1 << n):
        x = 0
        for i in range(n):
            if (mask >> i) & 1:
                x ^= a[i]
        values.add(x)
    return sorted(values)[k - 1]

def gen_small(rng):
    return [
        ([], 1),
        ([0], 1),
        ([5], 1),
        ([5], 2),
        ([5, 5], 2),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2], 3),
        ([1, 2], 4),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([1, 2, 3], 4),
        ([3, 5], 1),
        ([3, 5], 2),
        ([3, 5], 3),
        ([3, 5], 4),
        ([7, 6], 1),
        ([7, 6], 2),
        ([7, 6], 3),
        ([7, 6], 4),
        ([8, 4, 2, 1], 5),
        ([2 ** 64 - 1], 2),
        ([0, 0, 0], 1),
        ([9, 9, 9], 2),
        ([0, 5], 2),
        ([1, 1, 2], 4),
        ([2, 3], 4),
        ([4, 6, 2], 4),
        ([1, 4, 8], 8),
        ([3, 6, 5], 4),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        a = [rng.getrandbits(64) for _ in range(60)]
        pivots = {}
        for x in a:
            v = x
            while v:
                p = v.bit_length() - 1
                if p in pivots:
                    v ^= pivots[p]
                else:
                    pivots[p] = v
                    break
        rank = len(pivots)
        k = rng.randint(1, 1 << rank)
        out.append((a, k))
    return out
