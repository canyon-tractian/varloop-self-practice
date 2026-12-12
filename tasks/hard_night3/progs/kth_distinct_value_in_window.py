SPEC = '''
kth_distinct_value_in_window(nums, window_size, k)

Given an integer array nums, a window size window_size, and an integer k, consider every contiguous sliding window nums[i:i + window_size] for i = 0, 1, ..., len(nums) - window_size.

A value is "common" if it appears at least once in every sliding window. Return the kth smallest common value, using 1-based indexing. If nums is empty, if window_size < 1, if window_size > len(nums), if k < 1, or if fewer than k common values exist, return None.

Input size limits: 0 <= len(nums) <= 200000, 1 <= window_size <= len(nums) when nums is nonempty, -10^9 <= nums[i] <= 10^9, and 1 <= k <= 200000. The solution must handle the largest sizes in about a second.

Worked example:
nums = [5, 1, 5, 2, 5], window_size = 2, k = 1
Windows: [5,1], [1,5], [5,2], [2,5]
The only value appearing in all four windows is 5, so the return value is 5.
'''

ENTRY = "kth_distinct_value_in_window"

def brute(nums, window_size, k):
    n = len(nums)
    if n == 0 or window_size < 1 or window_size > n or k < 1:
        return None
    common = None
    for i in range(0, n - window_size + 1):
        s = set(nums[i:i + window_size])
        common = s if common is None else common.intersection(s)
        if not common:
            return None
    vals = sorted(common)
    if k > len(vals):
        return None
    return vals[k - 1]

def gen_small(rng):
    cases = [
        ([], 1, 1),
        ([], 5, 1),
        ([7], 1, 1),
        ([7], 2, 1),
        ([1, 2], 2, 1),
        ([1, 2], 1, 1),
        ([1, 2], 1, 2),
        ([3, 3, 3, 3], 2, 1),
        ([3, 3, 3, 3], 2, 2),
        ([1, 2, 3, 1, 2, 3], 3, 1),
        ([5, 1, 5, 2, 5], 2, 1),
        ([5, 1, 5, 2, 5], 2, 2),
        ([9, 9, 9, 9, 9], 3, 1),
        ([9, 9, 9, 9, 9], 3, 2),
        ([-5, -5, 7, -5], 2, 1),
        ([10**9, -10**9, 10**9], 2, 1),
        ([1, 1, 2, 2, 1, 1], 2, 1),
        ([4, 4, 4, 1, 1, 1], 3, 1),
        ([2, 2, 1, 1, 2, 2], 3, 1),
        ([1, 2, 2, 1, 1, 2], 2, 1),
    ]
    while len(cases) < 28:
        n = rng.randint(1, 8)
        w = rng.randint(1, n)
        vals = [rng.randint(-3, 3) for _ in range(n)]
        k = rng.randint(1, 4)
        cases.append((vals, w, k))
    return cases

def gen_large(rng):
    cases = []
    n = 200000
    w = 100000
    for common in (7, 9, 13):
        nums = [rng.randint(1, 10**9) for _ in range(n)]
        nums[w - 1] = common
        nums[w] = common
        cases.append((nums, w, 1))
    return cases
