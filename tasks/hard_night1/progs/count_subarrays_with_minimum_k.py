SPEC = '''
count_subarrays_with_minimum_k(nums, k)

Given a nonnegative integer array nums and a nonnegative integer target k, return the number of nonempty contiguous subarrays whose minimum element equals k.

Rules:
- nums may be empty; then return 0.
- k may be larger than every element of nums, smaller than every element, or absent from nums; then return 0.
- All array values and k are nonnegative integers.
- The answer can exceed 32-bit range; return a Python integer.
- Input size limits: 0 <= len(nums) <= 200000, 0 <= nums[i] <= 1000000000, and 0 <= k <= 1000000000.
- The solution must handle the largest sizes in about one second.

Worked example:
nums = [1, 2, 1, 3, 1]
k = 1
Return 13.
'''

ENTRY = "count_subarrays_with_minimum_k"

def brute(nums, k):
    count = 0
    n = len(nums)
    for i in range(n):
        for j in range(i, n):
            if min(nums[i:j + 1]) == k:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 7),
        ([5], 5),
        ([5], 3),
        ([0], 0),
        ([0], 1),
        ([2, 2, 2], 2),
        ([2, 2, 2], 1),
        ([0, 0, 0], 0),
        ([1000000000], 1000000000),
        ([1000000000], 999999999),
        ([1, 2, 3], 4),
        ([1, 2, 3], 0),
        ([3, 2, 1], 1),
        ([3, 2, 1], 3),
        ([1, 1, 2, 2, 1], 1),
        ([1, 1, 2, 2, 1], 2),
        ([2, 1, 2, 1, 2], 1),
        ([2, 1, 2, 1, 2], 2),
        ([5, 5, 5, 5], 5),
        ([5, 5, 5, 5], 6),
        ([0, 1, 0, 1, 0], 0),
        ([0, 1, 0, 1, 0], 1),
        ([4, 4, 3, 4, 4], 3),
        ([4, 4, 3, 4, 4], 4),
        ([7], 0),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        nums = [rng.randint(0, 4) for _ in range(n)]
        k = rng.randint(0, 4)
        cases.append((nums, k))
    return cases

def gen_large(rng):
    n = 200000
    all_zeros = [0] * n
    alternating = [0 if i % 2 == 0 else 1 for i in range(n)]
    random_values = [rng.randint(0, 2) for _ in range(n)]
    return [
        (all_zeros, 0),
        (alternating, 0),
        (random_values, 2),
    ]
