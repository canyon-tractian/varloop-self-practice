import random

SPEC = '''
sliding_window_max_frequency_distinct_count(arr, k)

Given an integer array arr and a positive integer window length k, consider every contiguous length-k window in arr. For each window, compute the frequency of each distinct value inside that window. Let max_freq be the largest frequency among those distinct values. Count how many distinct values have frequency exactly max_freq. Return the sum of those counts over all windows.

Rules:
- arr may be empty.
- k is a positive integer.
- If k > len(arr), or arr is empty, return 0.
- Distinct values are compared by integer value, not by position.
- Ties at the maximal frequency all count.
- Return a plain integer.

Input size limits:
- 0 <= len(arr) <= 200000
- 1 <= k <= len(arr), otherwise return 0
- integer values in arr are between -10^9 and 10^9
- The solution must handle the largest sizes in about one second.

Worked example:
arr = [1, 2, 1, 3, 2, 2], k = 3
Windows and counts:
[1, 2, 1] -> max frequency 2, one distinct value at max frequency -> 1
[2, 1, 3] -> max frequency 1, three distinct values at max frequency -> 3
[1, 3, 2] -> max frequency 1, three distinct values at max frequency -> 3
[3, 2, 2] -> max frequency 2, one distinct value at max frequency -> 1
Return 1 + 3 + 3 + 1 = 8.
'''

ENTRY = "sliding_window_max_frequency_distinct_count"

def brute(arr, k):
    if k <= 0 or k > len(arr):
        return 0
    total = 0
    for start in range(0, len(arr) - k + 1):
        window = arr[start:start + k]
        freq = {}
        for x in window:
            freq[x] = freq.get(x, 0) + 1
        max_freq = max(freq.values())
        total += sum(1 for f in freq.values() if f == max_freq)
    return total

def gen_small(rng):
    return [
        ([], 1),
        ([], 3),
        ([7], 1),
        ([7], 2),
        ([1, 1, 1, 1], 2),
        ([1, 2, 1, 2], 2),
        ([1, 2, 3], 3),
        ([2, 2, 2, 1], 2),
        ([1, 2, 2, 3, 3, 3], 3),
        ([5, 5, 5, 5, 5], 4),
        ([1, 1, 2, 2, 3, 3], 2),
        ([1, 2, 3, 4, 5], 5),
        ([9, 9, 8, 8, 7], 3),
        ([1, 2, 2, 1, 2], 3),
        ([3, 3, 3, 3, 3, 3], 3),
        ([1, 1, 1, 2, 2, 2], 4),
        ([4, 4, 1, 1, 2, 2], 2),
        ([1, 2, 1, 2, 1, 2], 4),
        ([7, 7, 7, 7, 7, 7, 7], 7),
        ([1, 2, 3, 4, 5, 6], 4),
        ([2, 1, 2, 1, 2, 1], 3),
        ([1, 1, 2, 2, 1, 1], 3),
        ([5, 1, 5, 1, 5, 1], 2),
        ([1, 2, 3, 4, 5, 6, 7], 3),
        ([8, 8, 8, 8, 8, 8, 8, 8], 5),
        ([1, 2, 3, 1, 2, 3, 1, 2, 3], 3),
        ([10, 20, 30, 40, 50, 60], 2),
        ([1, 1, 1, 1, 1, 1, 1, 1], 6),
        ([2, 2, 1, 1, 2, 2, 1, 1], 4),
        ([3, 1, 2, 3, 1, 2, 3, 1, 2], 5),
    ]

def gen_large(rng):
    arr1 = [rng.randint(1, 1000) for _ in range(200000)]
    arr2 = [rng.randint(-1000, 1000) for _ in range(200000)]
    arr3 = [rng.randint(1, 500) for _ in range(200000)]
    return [
        (arr1, 50000),
        (arr2, 100000),
        (arr3, 200000),
    ]
