import itertools

SPEC = '''
bounded_deficit_prefix_smoothing(nums, limits, target)

You are given:
- nums: a list of n integers, each between -1000 and 1000 inclusive.
- limits: a list of n nonnegative integers, each between 0 and 100 inclusive.
- target: an integer between -1000 and 1000 inclusive.

For each element index j from 0 to n-1, choose an integer deficit x_j with 0 <= x_j <= limits[j].
Let b_j = nums[j] - x_j.
For each prefix i from 0 to n-1, let P_i = b_0 + b_1 + ... + b_i.
The penalty of prefix i is abs(P_i - (i + 1) * target).

Return the minimum possible value of max_{0 <= i < n} penalty_i over all valid deficit choices.
If n == 0, return 0.

The solution must handle n up to 2000, with nums and target in [-1000, 1000] and limits in [0, 100], in about one second.

Example:
bounded_deficit_prefix_smoothing([5, 1, 4], [2, 2, 2], 2) returns 1.
'''

ENTRY = "bounded_deficit_prefix_smoothing"


def brute(nums, limits, target):
    n = len(nums)
    if n == 0:
        return 0
    best = None
    for x in itertools.product(*[range(limit + 1) for limit in limits]):
        prefix = 0
        max_penalty = 0
        for i in range(n):
            prefix += nums[i] - x[i]
            penalty = abs(prefix - (i + 1) * target)
            if penalty > max_penalty:
                max_penalty = penalty
        if best is None or max_penalty < best:
            best = max_penalty
    return best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [], 7),
        ([0], [0], 0),
        ([0], [0], 4),
        ([10], [0], 0),
        ([10], [5], 0),
        ([10], [20], 0),
        ([3], [2], 1),
        ([3], [1], 1),
        ([1, 2], [0, 0], 1),
        ([1, 2], [1, 1], 1),
        ([5, 1, 4], [2, 2, 2], 2),
        ([0, 0, 0], [2, 2, 2], 0),
        ([0, 0, 0], [2, 2, 2], 1),
        ([-5, 5], [3, 3], 0),
        ([2, 2, 2], [1, 1, 1], 2),
        ([2, 2, 2], [1, 1, 1], 3),
        ([1, 1, 1, 1], [1, 1, 1, 1], 1),
        ([1, 1, 1, 1], [1, 1, 1, 1], 2),
        ([7, -7, 7], [2, 2, 2], 0),
        ([0, 10], [5, 0], 0),
        ([0, 10], [5, 10], 0),
        ([100, -100], [50, 50], 0),
        ([100, -100], [100, 100], 0),
        ([5, 5, 5, 5], [0, 0, 0, 0], 2),
        ([5, 5, 5, 5], [1, 1, 1, 1], 2),
        ([-3, 4, -5], [2, 1, 2], -1),
        ([2, -1, 3, -2], [1, 2, 0, 1], 0),
        ([1, 2, 3, 4, 5], [1, 1, 1, 1, 1], 3),
        ([9, 9, 9, 9, 9], [2, 2, 2, 2, 2], 0),
    ]
    for _ in range(8):
        n = rng.randint(0, 4)
        nums = [rng.randint(-3, 3) for _ in range(n)]
        limits = [rng.randint(0, 2) for _ in range(n)]
        target = rng.randint(-2, 2)
        cases.append((nums, limits, target))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        nums = [rng.randint(-1000, 1000) for _ in range(n)]
        limits = [rng.randint(0, 100) for _ in range(n)]
        target = rng.randint(-1000, 1000)
        cases.append((nums, limits, target))
    return cases
