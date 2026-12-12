import math

SPEC = '''
sliding_xor_quantile_threshold_count(nums, k, q, threshold)

You are given a list `nums` of nonnegative integers, a window size `k >= 1`, a quantile `q` in the open interval (0, 1], and an integer `threshold`.

For every consecutive window of length `k` in `nums`, compute its xor-quantile as follows:
- Let `c = ceil(q * k)`.
- For each value `v` in the window, let `freq(v)` be the number of occurrences of `v` in the window.
- Include `v` in the xor-quantile exactly when `freq(v) >= c`.
- The xor-quantile is the bitwise xor of all included values. The xor of the empty set is 0.

Return the number of length-`k` windows whose xor-quantile is strictly greater than `threshold`.

Rules:
- Windows are consecutive sublists `nums[i:i + k]` for `0 <= i <= len(nums) - k`.
- If `len(nums) < k`, return 0.
- `q` is a float in `(0, 1]`; `k` is an integer; `threshold` is an integer.
- Values in `nums` are nonnegative integers.
- Return a Python int.

Input size limits: `len(nums) <= 350000`, `1 <= k <= 200`, `0 < q <= 1`. A correct solution must handle the largest sizes in about a second.

Worked example:
`nums = [5, 5, 7, 5, 7]`, `k = 3`, `q = 0.5`, `threshold = 6`.
`c = ceil(0.5 * 3) = 2`.
Windows:
- `[5, 5, 7]`: values with frequency >= 2 are `{5}`, xor-quantile = 5.
- `[5, 7, 5]`: values with frequency >= 2 are `{5}`, xor-quantile = 5.
- `[7, 5, 7]`: values with frequency >= 2 are `{7}`, xor-quantile = 7.
Only one window has xor-quantile > 6, so the return value is `1`.
'''

ENTRY = "sliding_xor_quantile_threshold_count"

def brute(nums, k, q, threshold):
    if k < 1 or len(nums) < k:
        return 0
    c = math.ceil(q * k)
    count = 0
    for i in range(0, len(nums) - k + 1):
        window = nums[i:i + k]
        freq = {}
        for v in window:
            freq[v] = freq.get(v, 0) + 1
        xor_quantile = 0
        for v, f in freq.items():
            if f >= c:
                xor_quantile ^= v
        if xor_quantile > threshold:
            count += 1
    return count

def gen_small(rng):
    return [
        ([], 1, 0.5, 0),
        ([5], 1, 1.0, 0),
        ([5], 2, 0.5, 0),
        ([7], 1, 0.5, 7),
        ([7], 1, 0.5, 6),
        ([1, 1], 2, 1.0, 0),
        ([1, 2], 2, 1.0, 0),
        ([1, 1, 2], 2, 0.5, 0),
        ([1, 1, 2], 2, 1.0, 0),
        ([3, 3, 3, 4], 3, 0.5, 0),
        ([3, 3, 4, 4], 2, 0.5, 0),
        ([9, 9, 9, 9], 4, 1.0, 8),
        ([9, 9, 9, 9], 4, 1.0, 9),
        ([1, 2, 3, 4], 4, 0.5, 0),
        ([2, 2, 2, 2, 2], 5, 0.5, 0),
        ([2, 2, 2, 3, 3], 5, 0.5, 0),
        ([2, 2, 3, 3, 4], 5, 0.5, 0),
        ([5, 5, 6, 6, 7], 5, 0.5, 0),
        ([5, 5, 5, 6, 6], 5, 0.5, 4),
        ([5, 5, 5, 6, 6], 5, 0.5, 5),
        ([1, 1, 2, 2, 3, 3], 6, 0.5, 0),
        ([1, 1, 1, 2, 2, 2], 6, 0.5, 0),
        ([1, 1, 1, 2, 2, 2], 6, 0.5, 2),
        ([1, 1, 1, 2, 2, 2], 6, 0.5, 3),
        ([8, 8, 8, 8, 8, 8], 6, 0.5, 7),
        ([8, 8, 8, 8, 8, 8], 6, 0.5, 8),
        ([10, 20, 30, 40, 50], 5, 0.25, 0),
        ([1, 2, 3, 4, 5], 5, 0.5, 100),
        ([4, 4, 4, 4, 4, 4, 4], 7, 0.5, 3),
        ([4, 4, 4, 4, 4, 4, 4], 7, 0.5, 4),
    ]

def gen_large(rng):
    nums1 = [rng.randint(0, 1) for _ in range(350000)]
    nums2 = [rng.randint(0, 1) for _ in range(350000)]
    nums3 = (([1] * 150 + [0] * 150) * 1167)[:350000]
    return [
        (nums1, 160, 0.5, 0),
        (nums2, 200, 0.25, 0),
        (nums3, 150, 1.0, 0),
    ]
