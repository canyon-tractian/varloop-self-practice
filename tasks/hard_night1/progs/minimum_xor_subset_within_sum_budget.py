SPEC = '''minimum_xor_subset_within_sum_budget(nums, budget):
Given a list nums of n nonnegative integers and an integer budget >= 0, choose a nonempty subset of the elements and compute the bitwise XOR of the chosen values. Return the minimum XOR value attainable among all nonempty subsets whose sum of chosen values is <= budget. Return -1 when no nonempty subset satisfies the constraint.

Rules:
- 0 <= n <= 100000.
- 0 <= nums[i] <= 1000000000.
- 0 <= budget <= 1000000000.
- Subsets are nonempty; selecting the same element twice is not allowed.
- The solution must handle the largest sizes in about one second.

Worked example:
nums = [1, 2, 3], budget = 3
Valid nonempty subsets include {1} with sum 1 and xor 1, {2} with sum 2 and xor 2, {3} with sum 3 and xor 3, and {1, 2} with sum 3 and xor 3.
The minimum xor is 1, so the function returns 1.'''

ENTRY = "minimum_xor_subset_within_sum_budget"

def brute(nums, budget):
    n = len(nums)
    best = None
    for mask in range(1, 1 << n):
        total = 0
        value = 0
        for i in range(n):
            if (mask >> i) & 1:
                total += nums[i]
                value ^= nums[i]
        if total <= budget:
            if best is None or value < best:
                best = value
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 10),
        ([0], 0),
        ([0], 5),
        ([5], 4),
        ([5], 5),
        ([1], 0),
        ([2, 3], 5),
        ([1, 2, 3], 3),
        ([4, 4, 4], 8),
        ([7, 8, 9], 10),
        ([1, 1, 1, 1], 3),
        ([2, 4, 8], 14),
        ([3, 5, 6], 8),
        ([0, 0, 0], 0),
        ([10, 20, 30], 15),
        ([1, 2, 4, 8], 7),
        ([6, 6, 6, 6], 12),
        ([9, 9], 18),
        ([1, 3, 5, 7], 16),
    ]
    while len(cases) < 28:
        n = rng.randint(1, 8)
        nums = [rng.randint(0, 9) for _ in range(n)]
        budget = rng.randint(0, 12)
        cases.append((nums, budget))
    return cases

def gen_large(rng):
    cases = []
    nums = [rng.randint(0, 7) for _ in range(100000)]
    cases.append((nums, 1000))
    nums = [rng.randint(0, 15) for _ in range(100000)]
    cases.append((nums, 1000))
    nums = [rng.randint(0, 31) for _ in range(100000)]
    cases.append((nums, 512))
    return cases
