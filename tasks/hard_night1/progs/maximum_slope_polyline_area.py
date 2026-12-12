SPEC = '''
maximum_slope_polyline_area(n, target)

Given n unit horizontal steps and an integer target, choose n integers s_1, ..., s_n such that:
- -2 <= s_i <= 2 for every i;
- s_1 <= s_2 <= ... <= s_n;
- s_1 + ... + s_n == target.

The polyline starts at (0, 0), passes through (i, y_i) where y_i = s_1 + ... + s_i, and ends at (n, target). Its area under the polyline from x = 0 to x = n is:

    sum_{i=1..n} (y_{i-1} + y_i) / 2

where y_0 = 0.

Return the maximum possible area as a float. If no valid nondecreasing slope sequence exists, return None.

Limits: 0 <= n <= 200000, -2n <= target <= 2n in valid inputs, and the solution must handle the largest sizes in about one second.

Worked example:
    maximum_slope_polyline_area(2, 1) == 0.5

Reason: valid slope pairs are (-1, 2) and (0, 1). The first gives area -0.5; the second gives y = (0, 0, 1) and area 0.5.
'''

ENTRY = "maximum_slope_polyline_area"

def brute(n, target):
    if n < 0:
        raise ValueError("n must be nonnegative")
    s = [0] * n
    best = None

    def rec(i, lower, acc):
        nonlocal best
        if i == n:
            if acc != target:
                return
            y = 0
            area = 0.0
            for j in range(n):
                y_prev = y
                y += s[j]
                area += (y_prev + y) / 2.0
            if best is None or area > best:
                best = area
            return
        for v in range(lower, 3):
            s[i] = v
            rec(i + 1, v, acc + v)

    rec(0, -2, 0)
    return best

def gen_small(rng):
    return [
        (0, 0), (0, 1),
        (1, -2), (1, -1), (1, 0), (1, 1), (1, 2),
        (2, -4), (2, -3), (2, -2), (2, -1), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4),
        (3, -6), (3, -5), (3, -4), (3, -3), (3, -2), (3, -1), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6),
        (4, -8), (4, -7), (4, -6), (4, -4), (4, -2), (4, 0), (4, 2), (4, 4), (4, 6), (4, 8),
    ]

def gen_large(rng):
    n = 200000
    return [
        (n, rng.randint(-2 * n, 2 * n)),
        (n, 2 * n),
        (n, -2 * n),
    ]
