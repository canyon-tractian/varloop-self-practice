SPEC = '''
sliding_window_kth_value(nums, window_size, k)

Given an integer array nums, an integer window_size, and an integer k, return a list containing, for every contiguous subarray of length window_size in nums (starting at index 0 through len(nums) - window_size), the kth smallest value in that subarray, where k is 1-based.

Rules:
- nums is a list of integers.
- If nums is empty, return [].
- Otherwise 1 <= window_size <= len(nums) and 1 <= k <= window_size.
- The returned list has length len(nums) - window_size + 1.
- Ties are counted with multiplicity.
- Values are ordinary Python integers.
- Input limits: 0 <= len(nums) <= 200000; 1 <= window_size <= len(nums) when nums is nonempty; 1 <= k <= window_size; every value is in [-1000000000, 1000000000].
- The solution must handle the largest allowed inputs in about a second.

Worked example:
sliding_window_kth_value([3, 1, 2, 1], 2, 2)
-> [3, 2, 2]
'''

ENTRY = "sliding_window_kth_value"

def brute(nums, window_size, k):
    if not nums:
        return []
    result = []
    for start in range(0, len(nums) - window_size + 1):
        window = nums[start:start + window_size]
        result.append(sorted(window)[k - 1])
    return result

def gen_small(rng):
    return [
        ([], 1, 1),
        ([7], 1, 1),
        ([5, 5, 5, 5], 2, 1),
        ([5, 5, 5, 5], 2, 2),
        ([10**9, -10**9, 0], 2, 1),
        ([10**9, -10**9, 0], 2, 2),
        ([4, 2, 3], 3, 2),
        ([4, 2, 3], 3, 1),
        ([4, 2, 3], 3, 3),
        ([1, 2, 3, 4, 5], 3, 2),
        ([9, 8, 7, 6, 5], 2, 1),
        ([9, 8, 7, 6, 5], 2, 2),
        ([2, 2, 1, 1], 2, 1),
        ([2, 2, 1, 1], 2, 2),
        ([3, 1, 2], 2, 2),
        ([3, 1, 2], 2, 1),
        ([0, 0, 0, 0, 0], 5, 3),
        ([-5, -1, -9, -3], 2, 1),
        ([-5, -1, -9, -3], 2, 2),
        ([1, 1, 2, 2, 3, 3], 3, 2),
        ([8, 1, 8, 1, 8], 3, 2),
        ([6, 6, 6, 1, 1], 4, 4),
        ([6, 6, 6, 1, 1], 4, 1),
        ([6, 6, 6, 1, 1], 4, 2),
        ([6, 6, 6, 1, 1], 4, 3),
        ([10, 20, 30, 40], 2, 1),
        ([10, 20, 30, 40], 2, 2),
        ([5, 1, 4, 2, 3], 3, 3),
        ([5, 1, 4, 2, 3], 3, 1),
        ([5, 1, 4, 2, 3], 3, 2),
    ]

def gen_large(rng):
    n = 200000
    return [
        ([rng.randint(-10**9, 10**9) for _ in range(n)], 100000, 50000),
        ([rng.randint(-10**9, 10**9) for _ in range(n)], 150000, 75000),
        ([rng.randint(-10**9, 10**9) for _ in range(n)], 200000, 100000),
    ]
