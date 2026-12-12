import random

SPEC = '''bitset_subset_matching_xor_budget(a, b): Given a list a of n nonnegative integers and an integer b, count the subsets of the indices 0..n-1 such that (1) the subset size is odd and (2) the bitwise XOR of the selected values has at most b set bits. Return the exact integer count. Indices are 0-based; XOR is bitwise XOR on nonnegative integers; "set bits" means Hamming weight. Input limits: 0 <= n <= 60; 0 <= a[i] < 2^18; 0 <= b <= 18. The largest inputs must be handled in about one second. Worked example: bitset_subset_matching_xor_budget([1, 2, 3], 1) == 3, because the qualifying odd subsets are {1}, {2}, and {1, 2, 3}, whose XORs are 1, 2, and 0.'''

ENTRY = "bitset_subset_matching_xor_budget"

def brute(a, b):
    n = len(a)
    total = 0
    for mask in range(1, 1 << n):
        if bin(mask).count("1") % 2 != 1:
            continue
        x = 0
        for i in range(n):
            if (mask >> i) & 1:
                x ^= a[i]
        if bin(x).count("1") <= b:
            total += 1
    return total

def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 18),
        ([0], 0),
        ([0], 18),
        ([1], 0),
        ([1], 1),
        ([1], 18),
        ([2], 0),
        ([3], 1),
        ([3], 2),
        ([0, 0], 0),
        ([1, 1], 0),
        ([1, 1], 1),
        ([1, 2], 1),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 0),
        ([5, 6, 7], 1),
        ([2 ** 18 - 1], 18),
        ([2 ** 18 - 1], 17),
        ([2 ** 18 - 1, 2 ** 18 - 1], 18),
        ([2 ** 18 - 1, 2 ** 18 - 1], 17),
        ([0, 1, 2, 3, 4], 2),
        ([7, 7, 7, 7], 3),
        ([9, 10, 11, 12], 4),
    ]
    for _ in range(15):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        b = rng.randint(0, 3)
        tuples.append((a, b))
    return tuples

def gen_large(rng):
    out = []
    for b in (0, 5, 18):
        a = [rng.randint(0, (1 << 18) - 1) for _ in range(60)]
        out.append((a, b))
    return out
