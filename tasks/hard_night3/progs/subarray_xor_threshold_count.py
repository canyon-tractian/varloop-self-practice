import random

SPEC = '''
subarray_xor_threshold_count(arr, T)

Given a list arr of nonnegative integers and an integer T, count the number of nonempty contiguous subarrays of arr whose bitwise XOR value is at most T.

Return a single integer: the number of such subarrays.

Rules:
- arr may be empty; then return 0.
- 0 <= len(arr) <= 100000.
- 0 <= arr[i] < 2**20 for every i.
- 0 <= T < 2**20.
- XOR means bitwise XOR.
- A subarray is contiguous and nonempty.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
arr = [1, 2, 3]
T = 2
Subarrays and XORs:
[1] -> 1 <= 2
[2] -> 2 <= 2
[3] -> 3 > 2
[1, 2] -> 3 > 2
[2, 3] -> 1 <= 2
[1, 2, 3] -> 0 <= 2
Answer: 4
'''

ENTRY = "subarray_xor_threshold_count"


def brute(arr, T):
    n = len(arr)
    total = 0
    for i in range(n):
        cur = 0
        for j in range(i, n):
            cur ^= arr[j]
            if cur <= T:
                total += 1
    return total


def gen_small(rng):
    max_v = 2**20 - 1
    cases = [
        ([], 5),
        ([0], 0),
        ([0], 10),
        ([7], 7),
        ([7], 6),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([5, 5], 0),
        ([5, 5], 5),
        ([0, 0, 0], 0),
        ([15], 15),
        ([15], 14),
        ([8, 4], 12),
        ([8, 4], 11),
        ([9, 6], 15),
        ([9, 6], 14),
        ([3, 6, 5], 7),
        ([1, 1, 1], 1),
        ([2, 3, 1], 2),
        ([10, 10, 10], 10),
        ([max_v], max_v),
        ([max_v], max_v - 1),
        ([max_v, max_v], 0),
        ([max_v, max_v], max_v),
        ([0, max_v], max_v),
        ([0, max_v], max_v - 1),
        ([1, 2, 4, 8], 7),
        ([1, 2, 4, 8], 15),
        ([1, 2, 4, 8], 0),
        ([5, 6, 7], 5),
    ]
    return cases


def gen_large(rng):
    max_v = 2**20 - 1
    cases = []
    for _ in range(3):
        arr = [rng.randint(0, max_v) for _ in range(100000)]
        T = rng.randint(0, max_v)
        cases.append((arr, T))
    return cases
