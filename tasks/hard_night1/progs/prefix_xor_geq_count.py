SPEC = '''
prefix_xor_geq_count(nums, K)

Given a list nums of integers and a nonnegative integer K, count the zero-based index pairs (i, j) such that 0 <= i < j < len(nums) and the bitwise XOR of the inclusive slice nums[i..j] is greater than or equal to K.

Return only the integer count of such pairs.

Rules:
- Indices are zero-based.
- The slice nums[i..j] includes both endpoints.
- XOR means bitwise XOR of nums[i], nums[i + 1], ..., nums[j].
- K is nonnegative.
- Input size limits: 0 <= len(nums) <= 200000; 0 <= nums[i] <= 2**30 - 1; 0 <= K <= 2**30 - 1.
- The solution must handle the largest sizes in about one second.

Worked example:
nums = [1, 2, 3, 4]
K = 3
The qualifying pairs are (0, 1), (0, 3), (1, 3), and (2, 3), so the return value is 4.
'''

ENTRY = "prefix_xor_geq_count"

def brute(nums, K):
    n = len(nums)
    count = 0
    for i in range(n):
        acc = 0
        for j in range(i, n):
            acc ^= nums[j]
            if j > i and acc >= K:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 7),
        ([0], 0),
        ([0], 1),
        ([5], 5),
        ([5], 6),
        ([7], 0),
        ([1, 1], 0),
        ([1, 1], 1),
        ([1, 1], 2),
        ([3, 3, 3], 0),
        ([3, 3, 3], 3),
        ([3, 3, 3], 4),
        ([8, 4, 2, 1], 15),
        ([8, 4, 2, 1], 16),
        ([10, 20, 30], 0),
        ([10, 20, 30], 100),
        ([2**30 - 1, 2**30 - 1], 0),
        ([2**30 - 1, 2**30 - 1], 1),
        ([2**30 - 1, 2**30 - 1], 2**30 - 1),
        ([2**30 - 1, 0], 2**30 - 1),
        ([2**30 - 1, 1], 2**30 - 1),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        nums = [rng.randint(0, 15) for _ in range(n)]
        K = rng.randint(0, 15)
        cases.append((nums, K))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        nums = [rng.randint(0, (1 << 30) - 1) for _ in range(n)]
        K = rng.randint(0, (1 << 30) - 1)
        cases.append((nums, K))
    return cases
