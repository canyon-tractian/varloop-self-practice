import random
import itertools

SPEC = '''
Task: count k-subsets of weighted integers whose xor lies within K in integer order of a reference value.

Signature:
count_k_subsets_with_bounded_xor_gap(values, k, K, target)

Return value:
An integer: the number of unordered k-element subsets of the indices 0..len(values)-1 such that, if x is the bitwise xor of the values at the chosen indices, abs(x - target) <= K.

Rules:
- values is a list of n nonnegative integers, 0 <= n <= 36, each value < 2**31.
- k is an integer. If k < 0 or k > n, return 0.
- K is a nonnegative integer <= 2**31.
- target is a nonnegative integer <= 2**31.
- Each index may be used at most once; subsets are unordered.
- The xor of an empty subset is 0.
- Input size limits: n up to 36, k up to 18, values up to 2**31 - 1, K and target up to 2**31 - 1. The largest inputs must be handled in about one second.

Worked example:
count_k_subsets_with_bounded_xor_gap([1, 2, 4], 2, 1, 3) == 1
Reason: the size-2 subsets have xors 1^2=3, 1^4=5, and 2^4=6; only x=3 satisfies abs(x - 3) <= 1.
'''

ENTRY = "count_k_subsets_with_bounded_xor_gap"

def brute(values, k, K, target):
    n = len(values)
    if k < 0 or k > n:
        return 0
    total = 0
    for idxs in itertools.combinations(range(n), k):
        x = 0
        for i in idxs:
            x ^= values[i]
        if abs(x - target) <= K:
            total += 1
    return total

def gen_small(rng):
    cases = [
        ([], 0, 0, 0),
        ([], 1, 5, 3),
        ([5], 0, 10, 100),
        ([5], 1, 0, 5),
        ([5], 1, 4, 0),
        ([5], 2, 10, 0),
        ([0, 0, 0], 2, 0, 0),
        ([1, 2, 3], 2, 1, 3),
        ([1, 2, 3], 3, 10, 0),
        ([7, 8, 9, 10], 2, 2, 15),
        ([1, 1, 1, 1], 2, 0, 0),
        ([2, 4, 8, 16], 2, 3, 6),
        ([2, 4, 8, 16], 2, 4, 6),
        ([2, 4, 8, 16], 3, 100, 0),
        ([15, 0, 15, 0], 2, 0, 0),
        ([9, 9, 9], 1, 0, 9),
        ([9, 9, 9], 2, 0, 0),
        ([9, 9, 9], 3, 0, 9),
        ([1, 2, 4, 8, 16], 2, 5, 7),
        ([1, 2, 4, 8, 16], 3, 5, 7),
        ([3, 6, 12, 24], 2, 1, 9),
        ([3, 6, 12, 24], 2, 2, 9),
        ([3, 6, 12, 24], 2, 3, 9),
        ([5, 5, 7, 7], 2, 0, 0),
        ([5, 5, 7, 7], 2, 2, 12),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        values = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(0, n)
        K = rng.randint(0, 10)
        target = rng.randint(0, 20)
        cases.append((values, k, K, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 36
        k = 18
        values = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        K = rng.randint(0, 2**31 - 1)
        target = rng.randint(0, 2**31 - 1)
        cases.append((values, k, K, target))
    return cases
