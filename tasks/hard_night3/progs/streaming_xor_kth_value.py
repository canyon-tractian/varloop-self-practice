import random

SPEC = '''
streaming_xor_kth_value(nums, W, k)

Given a list `nums` of n nonnegative integers, each less than 2**20, an integer window size `W >= 2`, and an integer rank `k` with `1 <= k <= W - 1`, process every start position `s` from `0` to `n - W` inclusive.

For each `s`, consider the adjacent pairs `(nums[i], nums[i + 1])` for `i = s, s + 1, ..., s + W - 2`. Compute their XOR values `nums[i] ^ nums[i + 1]`. Return a list of length `n - W + 1`, where position `s` is the kth smallest XOR value, using 1-based ranking, among those `W - 1` values.

Rules:
- If `n < W`, return `[]`.
- If `W < 2`, or `k < 1`, or `k > W - 1`, raise `ValueError`.
- Return only plain Python literals.
- Input limits: `n` up to 100000, `W` up to 5000, `k` up to `W - 1`, and each `nums[i]` up to `2**20 - 1`. The solution must handle the largest sizes in about a second.

Worked example:
`streaming_xor_kth_value([1, 2, 3, 4], 3, 2) == [3, 7]`
For `s = 0`, the XOR values are `[1 ^ 2, 2 ^ 3] = [3, 1]`, whose 2nd smallest value is `3`.
For `s = 1`, the XOR values are `[2 ^ 3, 3 ^ 4] = [1, 7]`, whose 2nd smallest value is `7`.
'''

ENTRY = "streaming_xor_kth_value"


def brute(nums, W, k):
    if W < 2:
        raise ValueError("W must be at least 2")
    if k < 1 or k > W - 1:
        raise ValueError("k is out of range")
    n = len(nums)
    if n < W:
        return []
    out = []
    for s in range(0, n - W + 1):
        vals = [nums[i] ^ nums[i + 1] for i in range(s, s + W - 1)]
        vals.sort()
        out.append(vals[k - 1])
    return out


def gen_small(rng):
    cases = [
        ([], 2, 1),
        ([7], 2, 1),
        ([7], 3, 1),
        ([1, 2], 2, 1),
        ([1, 2, 3], 2, 1),
        ([1, 2, 3], 3, 1),
        ([1, 2, 3], 3, 2),
        ([5, 5, 5, 5], 3, 1),
        ([5, 5, 5, 5], 3, 2),
        ([0, 2**20 - 1, 0], 3, 1),
        ([0, 2**20 - 1, 0], 3, 2),
        ([3, 1, 2, 3], 4, 2),
        ([9, 9, 9, 9, 9], 5, 3),
        ([1, 2, 3, 4, 5], 4, 2),
        ([1, 2, 3, 4, 5], 5, 4),
        ([0, 1, 0, 1, 0], 2, 1),
        ([0, 1, 0, 1, 0], 3, 2),
        ([2**20 - 1] * 6, 4, 2),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 7)
        if n < 2:
            W = 2
            k = 1
        else:
            W = rng.randint(2, min(n, 4))
            k = rng.randint(1, W - 1)
        nums = [rng.randint(0, 15) for _ in range(n)]
        cases.append((nums, W, k))
    return cases


def gen_large(rng):
    return [
        ([rng.randint(0, (1 << 20) - 1) for _ in range(100000)], 5000, 2500),
        ([rng.randint(0, (1 << 20) - 1) for _ in range(100000)], 5000, 1),
        ([rng.randint(0, (1 << 20) - 1) for _ in range(100000)], 5000, 4999),
    ]
