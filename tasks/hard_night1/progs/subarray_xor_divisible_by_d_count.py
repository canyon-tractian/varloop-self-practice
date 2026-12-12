SPEC = '''
subarray_xor_divisible_by_d_count(nums, d)

Return the number of nonempty subarrays of nums whose bitwise XOR of the subarray elements is congruent to 0 modulo d.

Rules:
- nums is a list of nonnegative integers.
- d is a positive power of two.
- 0 <= len(nums) <= 200000.
- 0 <= nums[i] < 2**31.
- 1 <= d <= 2**22, and d is a power of two.
- The return value is a Python integer.
- The largest inputs must be handled in about a second.
- Do not enumerate all subarrays.

Worked example:
subarray_xor_divisible_by_d_count([1, 2, 3], 4) == 1
'''

ENTRY = "subarray_xor_divisible_by_d_count"


def brute(nums, d):
    count = 0
    n = len(nums)
    for left in range(n):
        acc = 0
        for right in range(left, n):
            acc ^= nums[right]
            if acc % d == 0:
                count += 1
    return count


def gen_small(rng):
    cases = [
        ([], 1),
        ([], 8),
        ([], 2**22),
        ([0], 1),
        ([0], 4),
        ([0], 2**22),
        ([7], 2),
        ([7], 8),
        ([7], 16),
        ([5, 5], 2),
        ([5, 5], 8),
        ([3, 1, 2], 4),
        ([1, 2, 3], 4),
        ([2, 3, 1], 2),
        ([15, 15, 15], 16),
        ([0, 0, 0, 0], 4),
        ([1, 1, 2, 3, 5, 8], 8),
        ([2**31 - 1, 2**31 - 1], 2),
        ([2**31 - 1], 2**22),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        d = 1 << rng.randint(0, 4)
        nums = [rng.randint(0, 15) for _ in range(n)]
        cases.append((nums, d))
    return cases


def gen_large(rng):
    n = 200000
    return [
        ([rng.getrandbits(31) for _ in range(n)], 1),
        ([rng.getrandbits(31) for _ in range(n)], 1 << 20),
        ([rng.getrandbits(31) for _ in range(n)], 1 << 22),
    ]
