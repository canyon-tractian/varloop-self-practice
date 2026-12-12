import random

SPEC = '''
range_xor_less_than_count_budget(a, budget):
Given a list a of n nonnegative integers and an integer budget B, return the number of contiguous subarrays of a whose bitwise XOR is strictly less than B.

Rules:
- a_i are integers with 0 <= a_i < 2^20.
- 0 <= B <= 2^20.
- The XOR of a subarray is the bitwise XOR of its elements.
- Empty subarrays are not counted.
- Return a single integer.

Input size limits:
- 0 <= n <= 150000.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3], budget = 2
Subarrays and XORs:
[1] -> 1 < 2 yes
[2] -> 2 < 2 no
[3] -> 3 < 2 no
[1, 2] -> 3 < 2 no
[2, 3] -> 1 < 2 yes
[1, 2, 3] -> 0 < 2 yes
Return 3.
'''

ENTRY = "range_xor_less_than_count_budget"

def brute(a, budget):
    count = 0
    n = len(a)
    for i in range(n):
        x = 0
        for j in range(i, n):
            x ^= a[j]
            if x < budget:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], 5),
        ([0], 1),
        ([0], 0),
        ([5], 5),
        ([5], 6),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([1, 2, 3], 4),
        ([7, 7, 7], 8),
        ([0, 0, 0], 1),
        ([15], 16),
        ([15], 15),
        ([8, 9], 1),
        ([8, 9], 2),
        ([4, 4, 4, 4], 5),
        ([2, 3, 1], 2),
        ([2, 3, 1], 3),
        ([2, 3, 1], 4),
        ([6, 3, 5], 4),
        ([6, 3, 5], 5),
        ([6, 3, 5], 6),
        ([10, 5, 15], 8),
        ([10, 5, 15], 9),
        ([10, 5, 15], 16),
        ([1, 1, 1], 2),
        ([1, 1, 1], 1),
        ([3, 5, 6], 7),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        b = rng.randint(0, 16)
        tuples.append((a, b))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 150000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        b = rng.randint(0, 1 << 20)
        tuples.append((a, b))
    return tuples
