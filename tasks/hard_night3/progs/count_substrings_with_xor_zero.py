SPEC = '''
Count the number of nonempty contiguous subarrays of an integer array whose bitwise XOR is zero.

Function signature:
    count_substrings_with_xor_zero(nums) -> int

Rules:
    - nums is a list of integers.
    - Every element satisfies 0 <= nums[i] <= 1000000000.
    - The array length satisfies 0 <= len(nums) <= 200000.
    - A subarray is a contiguous nonempty slice nums[i:j+1].
    - The XOR of a subarray is the bitwise XOR of its elements.
    - Return the count of subarrays whose XOR equals 0.
    - The solution must handle the largest inputs in about one second.

Worked example:
    count_substrings_with_xor_zero([0, 0, 1]) == 3
    The zero-XOR subarrays are [0] at index 0, [0] at index 1, and [0, 0].
'''

ENTRY = "count_substrings_with_xor_zero"

def brute(nums):
    count = 0
    n = len(nums)
    for i in range(n):
        acc = 0
        for j in range(i, n):
            acc ^= nums[j]
            if acc == 0:
                count += 1
    return count

def gen_small(rng):
    cases = [
        [],
        [0],
        [1],
        [0, 0],
        [0, 0, 0],
        [1, 1],
        [2, 3, 1],
        [5, 7, 5, 7],
        [4, 4, 0, 4],
        [9, 9, 9, 9],
        [1, 2, 3, 1, 2, 3],
        [0, 1, 0, 2, 0],
        [7, 8, 15],
        [6, 3, 5],
        [10, 10, 10],
        [1, 1, 1, 1],
        [2, 2, 2, 2, 2],
        [3, 1, 2, 3, 1, 2],
        [0, 5, 5, 0],
        [8, 4, 12],
    ]
    while len(cases) < 28:
        n = rng.randint(0, 6)
        cases.append([rng.randint(0, 3) for _ in range(n)])
    return [(case,) for case in cases]

def gen_large(rng):
    cases = [
        [0] * 200000,
        [rng.randint(0, 1000000000) for _ in range(200000)],
        [rng.randint(0, 1000000000) for _ in range(200000)],
    ]
    return [(case,) for case in cases]
