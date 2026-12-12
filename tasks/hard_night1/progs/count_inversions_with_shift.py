import random

SPEC = '''
count_inversions_with_shift(arr, shift)

Given an integer array arr and an integer shift, return the number of pairs i < j for which arr[i] - arr[j] > shift.

Rules:
- arr is a list of integers.
- shift is an integer.
- Count only pairs (i, j) with 0 <= i < j < len(arr).
- The condition is strict: arr[i] - arr[j] must be greater than shift.
- Return a single integer.

Input size limits:
- 0 <= len(arr) <= 200000.
- -1000000000 <= arr[k] <= 1000000000.
- -1000000000 <= shift <= 1000000000.
- The solution must handle the largest inputs in about a second.

Worked example:
count_inversions_with_shift([5, 2, 4], 1) == 1
because only the pair (0, 1) satisfies 5 - 2 > 1.
'''

ENTRY = "count_inversions_with_shift"

def brute(arr, shift):
    total = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] - arr[j] > shift:
                total += 1
    return total

def gen_small(rng):
    return [
        ([], 0),
        ([], 5),
        ([7], 0),
        ([7], 100),
        ([7], -100),
        ([3, 3], 0),
        ([3, 3], -1),
        ([5, 1], 3),
        ([5, 1], 4),
        ([5, 1], 5),
        ([1, 5], -10),
        ([2, 2, 2, 2], 0),
        ([4, 1, 3, 1], 1),
        ([10, 9, 8, 7, 6], 2),
        ([6, 7, 8, 9, 10], 0),
        ([-5, -1, -10], 2),
        ([0, 0, 0, 0, 0], -3),
        ([100, 99, 98, 97, 96, 95], 4),
        ([50, 50, 49, 49, 48], 1),
        ([-100, -99, -98], -1),
        ([1, 2, 3, 4, 5], -10),
        ([5, 4, 3, 2, 1], 0),
        ([8, 3, 6, 1, 7], 2),
        ([7, 7, 6, 6, 5], 0),
        ([-50, -60, -70, -80], 9),
        ([1000000, 999999, 999998], 1),
        ([-1000000, -999999, -999998], -1),
        ([1, 1, 2, 2, 3, 3], 0),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1], 7),
        ([3, 1, 2], 1),
    ]

def gen_large(rng):
    return [
        ([rng.randint(-1000000000, 1000000000) for _ in range(200000)], rng.randint(-1000000000, 1000000000)),
        (list(range(200000, 0, -1)), 50000),
        ([rng.randint(0, 100) for _ in range(200000)], 10),
    ]
