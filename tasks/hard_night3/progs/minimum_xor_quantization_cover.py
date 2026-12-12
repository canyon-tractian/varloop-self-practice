import random

SPEC = '''
minimum_xor_quantization_cover(a, penalty)

Partition the sequence a into one or more nonempty contiguous segments.
For a segment, compute x = xor of its elements. The segment cost is:
    x + (penalty if x != 0 else 0)
The total cost is the sum of segment costs. Return the minimum possible total cost as an int.

Rules:
- a is a list of ints, 0 <= a[i] < 2^20.
- penalty is an int, 0 <= penalty <= 1000.
- len(a) <= 1500.
- The empty sequence has cost 0.
- Segments must be contiguous and nonempty.
- The solution must handle the largest sizes in about one second.

Worked example:
    minimum_xor_quantization_cover([1, 2, 4], 3)
    xor([1, 2, 4]) = 7, so the single segment costs 7 + 3 = 10.
    Other partitions cost more, so the return value is 10.
'''

ENTRY = "minimum_xor_quantization_cover"


def brute(a, penalty):
    n = len(a)
    if n == 0:
        return 0

    def xor_range(i, j):
        x = 0
        for k in range(i, j):
            x ^= a[k]
        return x

    def rec(i):
        if i == n:
            return 0
        best = None
        for j in range(i + 1, n + 1):
            x = xor_range(i, j)
            cost = x + (penalty if x != 0 else 0)
            total = cost + rec(j)
            if best is None or total < best:
                best = total
        return best

    return rec(0)


def gen_small(rng):
    return [
        ([], 0),
        ([], 5),
        ([0], 0),
        ([0], 7),
        ([5], 0),
        ([5], 3),
        ([1, 2, 4], 3),
        ([1, 2, 3], 5),
        ([7, 7], 2),
        ([1, 1, 2], 4),
        ([8, 8, 8, 8], 1),
        ([1, 2, 3, 4], 6),
        ([0, 0, 0], 9),
        ([2, 3, 1], 0),
        ([9, 9, 9], 10),
        ([5, 5, 1], 2),
        ([1, 2, 4, 7], 1),
        ([3, 3, 3, 3, 3], 5),
        ([6, 7, 8, 9], 4),
        ([1, 1, 1, 1], 0),
        ([4, 4, 2], 3),
        ([2, 2, 2, 2, 2], 7),
        ([10, 20, 30], 1),
        ([15, 15, 15, 15], 2),
        ([1, 3, 5, 7], 8),
        ([2, 4, 6, 8], 5),
        ([0, 1, 0, 2], 3),
        ([1, 0, 1, 0], 4),
        ([2, 0, 2, 0], 6),
        ([3, 0, 3, 0], 1),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        a = [rng.randrange(0, 2 ** 20) for _ in range(1500)]
        penalty = rng.randrange(0, 1001)
        cases.append((a, penalty))
    return cases
