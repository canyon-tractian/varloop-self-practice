SPEC = '''
two_queue_quantile_window_exceed_count(values, window_size, threshold)

You are given a list `values` of integers, an integer `window_size`, and a numeric `threshold`.
Consider every contiguous window of exactly `window_size` elements in `values`.
For a window, compute its median:
- if the window length is odd, the median is the middle element;
- if the window length is even, the median is the average of the two middle elements.

Count how many such windows have median strictly greater than `threshold`.
Return that count as an integer.

Rules:
- If `window_size <= 0` or `window_size > len(values)`, return `0`.
- `values` may contain duplicates and negative numbers.
- `threshold` may be an integer or a float.
- Do not modify `values`.
- Input size limits: `0 <= len(values) <= 200000`, `1 <= window_size <= 1000` (larger windows simply return `0` when `window_size > len(values)`), and values are integers in `[-1000000, 1000000]`.
- The solution must handle the largest inputs in about a second.

Worked example:
`values = [1, 2, 3, 4, 5, 6]`, `window_size = 3`, `threshold = 3`.
Windows and medians:
- `[1, 2, 3]` -> `2`, not above `3`
- `[2, 3, 4]` -> `3`, not above `3`
- `[3, 4, 5]` -> `4`, above `3`
- `[4, 5, 6]` -> `5`, above `3`
Return `2`.
'''

ENTRY = "two_queue_quantile_window_exceed_count"


def brute(values, window_size, threshold):
    n = len(values)
    if window_size <= 0 or window_size > n:
        return 0

    def median(window):
        s = sorted(window)
        m = len(s)
        if m % 2 == 1:
            return s[m // 2]
        return (s[m // 2 - 1] + s[m // 2]) / 2

    count = 0
    for i in range(0, n - window_size + 1):
        if median(values[i:i + window_size]) > threshold:
            count += 1
    return count


def gen_small(rng):
    cases = [
        ([], 1, 0),
        ([], 3, 5),
        ([5], 1, 4),
        ([5], 1, 5),
        ([5], 2, 0),
        ([1, 2, 3], 3, 2),
        ([1, 2, 3], 3, 3),
        ([1, 2, 3], 2, 1),
        ([1, 2, 3, 4], 4, 2),
        ([1, 2, 3, 4], 4, 2.5),
        ([10, 1, 9, 2, 8, 3], 6, 5),
        ([5, 5, 5, 5], 4, 4),
        ([5, 5, 5, 5], 4, 5),
        ([-10, -5, 0, 5, 10], 5, 0),
        ([-10, -5, 0, 5, 10], 5, -1),
        ([100, 1, 2, 3, 4, 5], 6, 50),
        ([1, 100, 2, 3, 4, 5], 6, 50),
        ([7, 7, 7, 7, 7], 5, 6),
        ([7, 7, 7, 7, 7], 5, 7),
        ([1, 2, 3, 4, 5, 6], 3, 3),
        ([1, 2, 3, 4, 5, 6], 3, 3.5),
        ([1, 2, 3, 4, 5, 6], 4, 3),
        ([1, 2, 3, 4, 5, 6], 4, 2.5),
        ([3, 1, 2, 4, 5], 5, 2),
        ([3, 1, 2, 4, 5], 5, 3),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        w = rng.randint(1, 5) if n else 1
        values = [rng.randint(-10, 10) for _ in range(n)]
        threshold = rng.choice([-5, -1, 0, 1, 5, 10, 2.5])
        cases.append((values, w, threshold))
    return cases[:30]


def gen_large(rng):
    cases = []
    for i in range(3):
        n = 200000
        w = 1000
        values = [rng.randint(-1000, 1000) for _ in range(n)]
        threshold = 0 if i == 0 else rng.choice([-100, 0, 100])
        cases.append((values, w, threshold))
    return cases
