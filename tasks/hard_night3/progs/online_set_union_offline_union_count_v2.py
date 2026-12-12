import random

SPEC = '''
online_set_union_offline_union_count_v2(nums, window)

nums: list of n integers, 0 <= n <= 300000.
window: integer w. If nums is empty, return 0. Otherwise 1 <= w <= n.

For every contiguous window nums[i:i+w], for i = 0 .. n-w, compute the
window signature as the bitwise xor of the window elements.
Equivalently, let p[0] = 0 and p[k] = xor of nums[:k] for k >= 1; then the
signature of window i is p[i+w] xor p[i].

Return the number of distinct window signatures over all windows.

Rules:
- xor is bitwise xor of nonnegative integers.
- Empty nums returns 0.
- If window < 1 or window > len(nums), return 0.
- Return a single int.
- Input sizes: n up to 300000, w up to n, values up to 2**63 - 1.
  A correct solution must handle the largest cases in about one second.

Worked example:
nums = [1, 2, 3, 4], window = 2
windows: [1,2] -> 3, [2,3] -> 1, [3,4] -> 7
distinct signatures: {3, 1, 7}
return 3
'''

ENTRY = "online_set_union_offline_union_count_v2"


def brute(nums, window):
    if not nums:
        return 0
    if window < 1 or window > len(nums):
        return 0
    seen = set()
    n = len(nums)
    for i in range(0, n - window + 1):
        x = 0
        for j in range(i, i + window):
            x ^= nums[j]
        seen.add(x)
    return len(seen)


def gen_small(rng):
    cases = [
        ([], 1),
        ([5], 1),
        ([5], 2),
        ([0, 0, 0], 2),
        ([7], 1),
        ([1, 2, 3, 4], 2),
        ([1, 2, 3, 4], 4),
        ([1, 2, 3, 4], 1),
        ([0, 0, 0, 0], 3),
        ([2**63 - 1, 2**63 - 1, 0], 2),
        ([10, 20, 30, 40, 50], 5),
        ([1, 1, 1, 1], 2),
        ([5, 5, 5, 5, 5], 1),
        ([9, 8, 7, 6, 5, 4], 3),
        ([3, 1, 4, 1, 5, 9, 2, 6], 4),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 8)
        nums = [rng.randint(0, 20) for _ in range(n)]
        if n == 0:
            w = 1
        else:
            w = rng.randint(1, n)
        cases.append((nums, w))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 300000
        w = 5000
        nums = [rng.randint(0, 2**63 - 1) for _ in range(n)]
        cases.append((nums, w))
    return cases
