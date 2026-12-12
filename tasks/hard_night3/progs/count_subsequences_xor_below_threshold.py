SPEC = '''
count_subsequences_xor_below_threshold(nums, threshold)

Given a nonnegative integer array nums and a nonnegative integer threshold, count all subsequences of nums whose bitwise XOR is at most threshold. A subsequence is a subset of the array elements; order does not matter. The empty subsequence has XOR 0 and is counted if 0 <= threshold. Return the number of such subsequences as a Python integer.

Input limits:
- 0 <= len(nums) <= 3000
- 0 <= nums[i] <= 2^20 - 1
- 0 <= threshold <= 2^20 - 1
- The answer can be as large as 2^3000.
- The solution must handle the largest inputs in about one second.

Worked example:
nums = [1, 2, 3], threshold = 1
The subsequence XORs are: 0, 1, 2, 3, 3, 2, 1, 0.
The subsequences with XOR <= 1 are: empty set, {1}, {2, 3}, {1, 2, 3}.
Return 4.
'''

ENTRY = "count_subsequences_xor_below_threshold"

def brute(nums, threshold):
    n = len(nums)
    total = 0
    for mask in range(1 << n):
        x = 0
        for i in range(n):
            if (mask >> i) & 1:
                x ^= nums[i]
        if x <= threshold:
            total += 1
    return total

def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 10),
        ([0], 0),
        ([0], 5),
        ([1], 0),
        ([1], 1),
        ([1], 2),
        ([2, 2], 0),
        ([2, 2], 2),
        ([1, 2, 3], 3),
        ([1, 2, 3], 2),
        ([7, 8, 15], 15),
        ([7, 8, 15], 14),
        ([0, 0, 0, 0], 0),
        ([5, 5, 5], 5),
        ([9, 6], 15),
        ([9, 6], 14),
        ([1024, 1025], 1024),
        ([1024, 1025], 1025),
        ([1024, 1025], 1023),
        ([15, 1, 2, 4], 15),
        ([15, 1, 2, 4], 7),
        ([8, 4, 2, 1], 15),
        ([8, 4, 2, 1], 8),
        ([3, 5, 6], 7),
        ([3, 5, 6], 6),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 9)
        nums = [rng.randint(0, 15) for _ in range(n)]
        threshold = rng.randint(0, 20)
        tuples.append((nums, threshold))
    return tuples

def gen_large(rng):
    tuples = []
    thresholds = [0, (1 << 20) - 1, None]
    for fixed in thresholds:
        n = 3000
        nums = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        threshold = fixed if fixed is not None else rng.randint(0, (1 << 20) - 1)
        tuples.append((nums, threshold))
    return tuples
