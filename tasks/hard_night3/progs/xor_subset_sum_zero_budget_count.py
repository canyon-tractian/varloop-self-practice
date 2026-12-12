import random

SPEC = '''
xor_subset_sum_zero_budget_count(a, B)

Given a list a of n integers and an integer B, count nonempty submasks (nonempty subsets of the indices of a) whose bitwise XOR is 0 and whose integer sum is at most B.

Return the count as an integer.

Rules:
- n is between 0 and 30 inclusive.
- Each a[i] is an integer with 0 <= a[i] < 2**31.
- B is a nonnegative integer with 0 <= B < 2**63.
- XOR is bitwise XOR.
- The empty submask is not counted.
- The solution must handle the largest allowed inputs, n = 30, in about a second.

Worked example:
xor_subset_sum_zero_budget_count([1, 2, 3], 6) == 1
Only the submask {1, 2, 3} has XOR 0 and sum 6.
'''

ENTRY = "xor_subset_sum_zero_budget_count"

def brute(a, B):
    n = len(a)
    count = 0
    for mask in range(1, 1 << n):
        x = 0
        s = 0
        for i in range(n):
            if (mask >> i) & 1:
                x ^= a[i]
                s += a[i]
        if x == 0 and s <= B:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 10),
        ([0], 0),
        ([0], 5),
        ([5], 4),
        ([5], 5),
        ([1, 1], 0),
        ([1, 1], 2),
        ([1, 2, 3], 6),
        ([1, 2, 3], 5),
        ([2, 3, 1], 6),
        ([4, 4, 4, 4], 16),
        ([4, 4, 4, 4], 15),
        ([7, 8, 15], 30),
        ([7, 8, 15], 29),
        ([1, 2, 4, 8], 15),
        ([1, 2, 4, 8], 14),
        ([3, 5, 6], 14),
        ([3, 5, 6], 13),
        ([9, 9, 9], 27),
        ([9, 9, 9], 26),
        ([10, 20, 30], 60),
        ([10, 20, 30], 59),
        ([0, 0, 0], 0),
        ([0, 0, 0], 1),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        B = rng.randint(0, 60)
        tuples.append((a, B))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        a = [rng.getrandbits(31) for _ in range(30)]
        B = rng.getrandbits(63)
        tuples.append((a, B))
    return tuples
