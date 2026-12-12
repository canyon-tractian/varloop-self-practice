import random
import itertools

SPEC = '''
minimum_xor_partition_with_residue_penalty(a, r)

Given a list a of n nonnegative integers and an integer r >= 2, partition a into one or more consecutive blocks. A block is XOR-disconnected iff the XOR of its elements is nonzero. For a block b, let x(b) be the XOR of b, weight(b) = len(b), and residue_penalty(b) = x(b) % r. The total cost is sum over blocks of weight(b) + residue_penalty(b). Return the minimum total cost over all partitions into XOR-disconnected blocks. If no such partition exists, return -1. An empty list returns 0.

Input limits: 0 <= n <= 1500, 0 <= a[i] < 2^32, 2 <= r <= 16. The solution must handle the largest sizes in about one second.

Example: minimum_xor_partition_with_residue_penalty([1, 2, 3], 4) returns 5, using blocks [1] and [2, 3].
'''

ENTRY = "minimum_xor_partition_with_residue_penalty"


def brute(a, r):
    n = len(a)
    if n == 0:
        return 0
    if n == 1:
        x = a[0]
        return -1 if x == 0 else 1 + (x % r)

    best = None
    for k in range(0, n):
        for cuts in itertools.combinations(range(1, n), k):
            prev = 0
            total = 0
            ok = True
            for c in cuts + (n,):
                x = 0
                for v in a[prev:c]:
                    x ^= v
                if x == 0:
                    ok = False
                    break
                total += (c - prev) + (x % r)
                prev = c
            if ok and (best is None or total < best):
                best = total
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], 2),
        ([0], 2),
        ([5], 3),
        ([0, 0], 2),
        ([1, 1], 2),
        ([1, 2, 3], 4),
        ([7, 8, 9, 10], 5),
        ([0, 1, 0, 2], 3),
        ([15, 15, 1], 2),
        ([1, 2, 3, 4, 5], 7),
        ([2, 3, 1, 6], 4),
        ([9, 9, 9, 9], 3),
        ([4, 5, 6, 7, 8, 9], 5),
        ([1] * 6, 2),
        ([2] * 5, 4),
        ([3] * 4, 3),
        ([0] * 3, 5),
        ([10, 20, 30, 40], 6),
        ([1, 3, 5, 7, 9, 11], 8),
        ([2, 4, 6, 8], 3),
        ([5, 5, 5], 2),
        ([8, 4, 2, 1], 5),
        ([6, 7, 8, 9, 10], 4),
        ([1, 2, 4, 8, 16], 3),
        ([3, 6, 12, 24], 5),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        r = rng.randint(2, 6)
        cases.append((a, r))
    return cases


def gen_large(rng):
    cases = []
    for r in (2, 7, 16):
        a = [rng.randint(0, (1 << 24) - 1) for _ in range(1500)]
        cases.append((a, r))
    return cases
