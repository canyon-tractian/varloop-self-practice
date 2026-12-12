SPEC = '''
sliding_window_medians(nums: list[int], k: int) -> list[float]

Given an integer list `nums` and an integer window size `k`, return the median of every contiguous length-`k` subarray of `nums`, in left-to-right order.

Rules:
- If `k <= 0`, return `[]`.
- If `k > len(nums)`, return `[]`.
- For a window of odd length, the median is the middle integer.
- For a window of even length, the median is the average of the two middle integers.
- Return a list of floats. Odd-length windows produce integral floats, such as `2.0`.
- Values in `nums` are integers from -10^9 to 10^9 inclusive.
- `len(nums)` is at most 200000 and `k` is at most 200000.
- The solution must handle `len(nums) = 200000` and `k = 1000` in about a second.

Worked example:
`nums = [1, 3, -1, -3, 5, 3, 6, 7]`, `k = 3`
returns `[1.0, -1.0, -1.0, 3.0, 5.0, 6.0]`
'''

ENTRY = "sliding_window_medians"

def brute(nums, k):
    if k <= 0:
        return []
    n = len(nums)
    result = []
    for start in range(0, n - k + 1):
        window = sorted(nums[start:start + k])
        m = len(window)
        if m % 2 == 1:
            result.append(float(window[m // 2]))
        else:
            result.append((window[m // 2 - 1] + window[m // 2]) / 2.0)
    return result

def gen_small(rng):
    cases = [
        ([], 1),
        ([], 5),
        ([7], 1),
        ([7], 2),
        ([1, 2], 2),
        ([1, 2, 3], 3),
        ([1, 2, 3, 4], 2),
        ([1, 2, 3, 4], 4),
        ([3, 1, 2], 3),
        ([2, 2, 2, 2], 2),
        ([-5, -1, 0, 10], 2),
        ([10 ** 9, -10 ** 9, 0], 3),
        ([1, 1, 2, 2], 2),
        ([5, 4, 3, 2, 1], 5),
        ([5, 4, 3, 2, 1], 1),
        ([0, 0, 0, 0, 0], 3),
        ([-100, -50, -25, 25, 50, 100], 4),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1], 7),
        ([1, 2, 3, 4, 5, 6], 3),
        ([100, -100, 50, -50, 25, -25], 6),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        nums = [rng.randint(-20, 20) for _ in range(n)]
        if n == 0:
            k = rng.randint(1, 3)
        else:
            k = rng.randint(1, n + 1)
        cases.append((nums, k))
    return cases

def gen_large(rng):
    cases = []
    n = 200000
    nums0 = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
    nums1 = list(range(n))
    rng.shuffle(nums1)
    nums2 = [0] * (n // 2) + [10 ** 9] * (n - n // 2)
    cases.append((nums0, 1000))
    cases.append((nums1, 1000))
    cases.append((nums2, 1000))
    return cases
