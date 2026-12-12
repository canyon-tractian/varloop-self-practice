import math
import random

SPEC = '''
nonincreasing_gcd_step_subarray_count(arr)

Given a list `arr` of positive integers, consider every contiguous subarray `arr[l:r+1]`.
For that subarray, form its consecutive element gcd sequence:

    g_i = gcd(arr[i], arr[i+1])   for i = l, l+1, ..., r-1

The sequence is nonincreasing if g_l >= g_{l+1} >= ... >= g_{r-1}.
A subarray of length 0 is not considered; a subarray of length 1 has an empty gcd sequence and is valid.

Return the number of subarrays whose consecutive element gcd sequence is nonincreasing.

Input limits:
- 0 <= len(arr) <= 200000
- 1 <= arr[i] <= 10^9
- The solution must handle the largest inputs in about one second.

Worked example:
    arr = [6, 9, 3]
    adjacent gcds are gcd(6, 9) = 3 and gcd(9, 3) = 3.
    Valid subarrays are: [6], [9], [3], [6, 9], [9, 3], [6, 9, 3].
    Return 6.
'''

ENTRY = "nonincreasing_gcd_step_subarray_count"

def brute(arr):
    n = len(arr)
    total = 0
    for l in range(n):
        for r in range(l, n):
            gs = [math.gcd(arr[i], arr[i + 1]) for i in range(l, r)]
            ok = True
            for i in range(1, len(gs)):
                if gs[i] > gs[i - 1]:
                    ok = False
                    break
            if ok:
                total += 1
    return total

def gen_small(rng):
    cases = [
        [],
        [5],
        [1],
        [7, 7],
        [6, 9, 3],
        [2, 4, 8],
        [8, 4, 2],
        [6, 10, 15],
        [12, 18, 24],
        [9, 6, 3],
        [5, 5, 5],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [10, 15, 25],
        [20, 30, 45],
        [2, 2, 3],
        [3, 2, 2],
        [6, 3, 9],
        [9, 3, 6],
        [8, 12, 18],
        [18, 12, 8],
        [7, 14, 28],
        [28, 14, 7],
        [100, 50, 25],
        [25, 50, 100],
        [6, 9, 12],
        [12, 9, 6],
        [15, 10, 5],
        [5, 10, 15],
        [4, 6, 9],
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        cases.append([rng.choice([1, 2, 3, 4, 6, 9, 12, 15, 20]) for _ in range(n)])
    return [(case,) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        arr = [rng.randint(1, 10 ** 9) for _ in range(n)]
        cases.append((arr,))
    return cases
