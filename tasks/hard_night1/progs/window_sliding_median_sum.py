SPEC = '''
Task: window_sliding_median_sum(arr, k)

Given a list arr of integers and an integer k, consider every contiguous window arr[i:i + k] for i = 0, 1, ..., len(arr) - k. For each window, compute its median: sort the window; if k is odd, the median is the middle element; if k is even, the median is the average of the two middle elements. Return the sum of those medians. If k < 1 or k > len(arr), return 0.

Input limits: len(arr) <= 150000; for valid inputs 1 <= k <= len(arr); arr values are integers in [-1000000000, 1000000000]. The solution must handle the largest sizes in about a second.

Worked example: window_sliding_median_sum([1, 3, 2, 6, 5, 4], 3) == 15. The windows are [1, 3, 2], [3, 2, 6], [2, 6, 5], [6, 5, 4], with medians 2, 3, 5, 5, whose sum is 15.
'''

ENTRY = "window_sliding_median_sum"

def brute(arr, k):
    if not isinstance(k, int) or isinstance(k, bool):
        return 0
    if k < 1 or k > len(arr):
        return 0
    total = 0
    for i in range(len(arr) - k + 1):
        window = sorted(arr[i:i + k])
        if k % 2 == 1:
            median = window[k // 2]
        else:
            median = (window[k // 2 - 1] + window[k // 2]) / 2
        total += median
    return total

def gen_small(rng):
    fixed = [
        ([], 1),
        ([], 0),
        ([7], 1),
        ([7], 2),
        ([7], 0),
        ([1, 2], 2),
        ([1, 2, 3, 4], 2),
        ([1, 2, 3, 4], 4),
        ([4, 4, 4, 1], 3),
        ([1, 2, 2, 3, 3, 4], 4),
        ([5, 5, 5, 5], 2),
        ([-3, -1, 0, 2], 2),
        ([1000000000, -1000000000, 0], 3),
        ([2, 2, 2, 2, 2], 5),
        ([9, 1, 8, 2, 7, 3], 3),
        ([1, 2, 3], 1),
        ([1, 2, 3], 3),
        ([1, 2, 3], 4),
        ([3, 1, 2], 2),
        ([0, 0, 0, 0, 0, 0], 6),
        ([8, 8, 1, 1], 2),
        ([6, 6, 6, 6, 6, 6, 6], 7),
        ([2, 4, 6, 8, 10], 5),
        ([-100, -50, 0, 50, 100], 5),
    ]
    random_cases = []
    for _ in range(8):
        n = rng.randint(0, 7)
        arr = [rng.randint(-5, 5) for _ in range(n)]
        k = rng.randint(0, n + 1)
        random_cases.append((arr, k))
    return fixed + random_cases

def gen_large(rng):
    n = 150000
    random_arr = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
    sorted_arr = list(range(n))
    duplicate_arr = [rng.randint(0, 10) for _ in range(n)]
    return [
        (random_arr, 8000),
        (sorted_arr, 6000),
        (duplicate_arr, 5000),
    ]
