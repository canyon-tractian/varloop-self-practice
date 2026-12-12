import random

SPEC = '''
sliding_window_count_xor_pair_target(arr, k, t)

Given an integer array `arr`, a window size `k`, and a target integer `t`, count, within every length-`k` contiguous window of `arr`, the number of unordered index pairs `(i, j)` with `i < j` inside that window whose elements satisfy `arr[i] ^ arr[j] == t`.

Return a list of integers, one count per valid length-`k` window, in left-to-right order. If `k < 1` or `k > len(arr)`, return `[]`.

Rules:
- `arr` is a list of nonnegative integers.
- `k` is an integer with `1 <= k <= 200`.
- `t` is a nonnegative integer.
- `0 <= len(arr) <= 100000`.
- Values in `arr` and `t` are less than `2**31`.
- Pairs are unordered and use indices inside the same window only.
- The solution must handle the largest sizes in about one second.

Worked example:
`sliding_window_count_xor_pair_target([1, 2, 3, 4], 2, 3)`
- Window `[1, 2]`: `1 ^ 2 == 3`, count `1`.
- Window `[2, 3]`: `2 ^ 3 == 1`, count `0`.
- Window `[3, 4]`: `3 ^ 4 == 7`, count `0`.
Return `[1, 0, 0]`.
'''

ENTRY = "sliding_window_count_xor_pair_target"


def brute(arr, k, t):
    if k < 1 or k > len(arr):
        return []
    counts = []
    for start in range(0, len(arr) - k + 1):
        window = arr[start:start + k]
        count = 0
        for i in range(k):
            for j in range(i + 1, k):
                if (window[i] ^ window[j]) == t:
                    count += 1
        counts.append(count)
    return counts


def gen_small(rng):
    return [
        ([], 1, 0),
        ([], 5, 7),
        ([0], 1, 0),
        ([7], 1, 7),
        ([7], 2, 7),
        ([1, 2], 1, 0),
        ([1, 2], 2, 3),
        ([1, 2], 2, 1),
        ([5, 5, 5], 3, 0),
        ([5, 5, 5], 3, 5),
        ([1, 2, 3, 4], 2, 3),
        ([1, 2, 3, 4], 2, 1),
        ([1, 2, 3, 4], 3, 0),
        ([1, 2, 3, 4], 4, 7),
        ([8, 9, 10, 11], 2, 3),
        ([3, 6, 5, 9], 2, 7),
        ([2, 4, 6, 8], 2, 2),
        ([1, 1, 2, 2], 2, 0),
        ([1, 1, 2, 2], 2, 3),
        ([10, 20, 30, 40], 2, 30),
        ([1, 2, 4, 8], 2, 6),
        ([15, 15, 15], 2, 0),
        ([15, 15, 15], 2, 15),
        ([7, 7, 8], 2, 15),
        ([0, 0, 0, 0], 2, 0),
        ([0, 1, 0, 1], 2, 1),
        ([9, 9, 9, 9], 4, 0),
        ([9, 9, 9, 9], 4, 9),
        ([1, 2, 3, 4, 5], 3, 1),
        ([1, 2, 3, 4, 5], 5, 0),
    ]


def gen_large(rng):
    tuples = []
    for t in [0, 1, rng.getrandbits(31)]:
        arr = [rng.getrandbits(31) for _ in range(100000)]
        tuples.append((arr, 200, t))
    return tuples
