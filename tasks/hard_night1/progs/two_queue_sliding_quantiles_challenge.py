SPEC = '''two_queue_sliding_quantiles_challenge(values, window, threshold)

You are given a list `values` of integers, a positive integer `window`, and an integer `threshold`. Consider every contiguous subarray of `values` whose length is exactly `window`. For each such subarray compute its median: if the length is odd, the middle element; if even, the average of the two middle elements. A window crosses the threshold exactly when its median is strictly greater than `threshold`.

Return the integer number of windows whose median is strictly greater than `threshold`. If `window` is larger than `len(values)`, return 0.

Input limits: `len(values)` is at most 50000, `window` is at most 5000, and all values and `threshold` are integers in [-1000000000, 1000000000]. The solution must handle the largest sizes in about one second.

Worked example: values=[1, 2, 3, 4, 5], window=3, threshold=3. The windows are [1, 2, 3] with median 2, [2, 3, 4] with median 3, and [3, 4, 5] with median 4. Only the last median is strictly greater than 3, so the return value is 1.
'''

ENTRY = "two_queue_sliding_quantiles_challenge"

def brute(values, window, threshold):
    n = len(values)
    if window <= 0 or n < window:
        return 0
    count = 0
    for i in range(0, n - window + 1):
        window_values = sorted(values[i:i + window])
        m = len(window_values)
        if m % 2 == 1:
            median = window_values[m // 2]
        else:
            median = (window_values[m // 2 - 1] + window_values[m // 2]) / 2
        if median > threshold:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 1, 0),
        ([5], 1, 0),
        ([5], 2, 0),
        ([1, 2, 3, 4], 2, 2),
        ([1, 2, 3, 4, 5], 3, 3),
        ([10, 20, 30, 40], 2, 25),
        ([7, 7, 7, 7], 4, 6),
        ([7, 7, 7, 7], 4, 7),
        ([-5, -1, 0, 5], 2, 0),
        ([100, -100, 50, -50], 2, 0),
        ([1, 2, 3, 4, 5, 6], 3, 3),
        ([1, 2, 3, 4, 5, 6], 4, 3),
        ([1, 1, 2, 2, 3, 3], 2, 1),
        ([9, 9, 9, 9, 9], 5, 8),
        ([9, 9, 9, 9, 9], 5, 9),
        ([-100, -50, 0, 50, 100], 3, 0),
        ([5, 5, 5, 5, 5], 1, 4),
        ([5, 5, 5, 5, 5], 5, 5),
        ([0, 0, 0, 0], 2, -1),
        ([0, 0, 0, 0], 2, 0),
        ([2, 4, 6, 8, 10], 4, 5),
        ([2, 4, 6, 8, 10], 4, 4),
        ([1, 2, 3, 4, 5, 6, 7], 7, 4),
        ([1, 2, 3, 4, 5, 6, 7], 7, 3),
        ([3, 1, 2], 3, 2),
        ([3, 1, 2], 3, 1),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        values = [rng.randint(-5, 5) for _ in range(n)]
        window = rng.randint(1, 4)
        threshold = rng.randint(-3, 3)
        cases.append((values, window, threshold))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        window = 5000
        values = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        threshold = rng.randint(-1000000000, 1000000000)
        cases.append((values, window, threshold))
    return cases
