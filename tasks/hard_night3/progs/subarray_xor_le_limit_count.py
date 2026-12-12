import random

SPEC = '''
subarray_xor_le_limit_count(a, K)

Given a list `a` of nonnegative integers and an integer `K`, return the number of nonempty contiguous subarrays of `a` whose bitwise XOR is less than or equal to `K`.

Rules:
- `a` may be empty; return 0.
- Subarrays are nonempty and contiguous.
- XOR is the bitwise XOR of the subarray elements.
- If `K` is negative, return 0.
- Input limits: 0 <= len(a) <= 100000; 0 <= a[i] <= 2**30 - 1; -1 <= K <= 2**30 - 1.
- The solution must handle the largest sizes in about one second.
- Arguments and return values are plain Python literals.

Worked example: subarray_xor_le_limit_count([1, 2, 3], 2) == 4.
'''

ENTRY = "subarray_xor_le_limit_count"

def brute(a, K):
    total = 0
    n = len(a)
    for i in range(n):
        acc = 0
        for j in range(i, n):
            acc ^= a[j]
            if acc <= K:
                total += 1
    return total

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([0], 0),
        ([0], 1),
        ([5], 5),
        ([5], 4),
        ([5], -1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([1, 2, 3], 0),
        ([0, 0, 0], 0),
        ([0, 0, 0], 1),
        ([7, 7, 7], 0),
        ([7, 7, 7], 7),
        ([1, 1, 2], 2),
        ([1, 1, 2], 3),
        ([3, 1, 2], 2),
        ([2, 3, 1], 2),
        ([9, 9, 9, 9], 0),
        ([9, 9, 9, 9], 9),
        ([5, 10, 15], 15),
        ([5, 10, 15], 14),
        ([0, 5, 0, 5], 5),
        ([0, 5, 0, 5], 4),
        ([15, 15, 15], 15),
        ([15, 15, 15], 14),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        K = rng.randint(-1, 15)
        cases.append((a, K))
    return cases

def gen_large(rng):
    cases = []
    for mode in ("zero", "max", "random"):
        n = 100000
        a = [rng.randint(0, (1 << 30) - 1) for _ in range(n)]
        if mode == "zero":
            K = 0
        elif mode == "max":
            K = (1 << 30) - 1
        else:
            K = rng.randint(0, (1 << 30) - 1)
        cases.append((a, K))
    return cases
