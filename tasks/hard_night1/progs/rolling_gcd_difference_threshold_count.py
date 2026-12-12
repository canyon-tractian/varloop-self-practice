import math

SPEC = '''
rolling_gcd_difference_threshold_count(a, T)

Given an integer array a and an integer T, count ordered pairs (i, j) with 0 <= i < j < len(a) such that:

- the cyclic segment between i and j is the forward segment a[i], a[i+1], ..., a[j];
- gcd(segment) is the greatest common divisor of all elements in that segment;
- gcd(i) means gcd of the single element a[i], i.e. a[i];
- the absolute difference abs(gcd(segment) - a[i]) is at most T.

Return the number of such pairs as an integer.

Rules:
- a is a list of integers; T is an integer.
- gcd(x, y) is the usual nonnegative greatest common divisor.
- The empty array and arrays of length 0 or 1 produce 0.
- Constraints: 0 <= len(a) <= 200000, 1 <= a[k] <= 10^9, 0 <= T <= 10^9.
- The solution must handle the largest sizes in about a second.

Worked example:
rolling_gcd_difference_threshold_count([12, 18, 24, 30], 6) == 3
'''

ENTRY = "rolling_gcd_difference_threshold_count"

def brute(a, T):
    n = len(a)
    count = 0
    for i in range(n):
        ai = a[i]
        for j in range(i + 1, n):
            g = ai
            for k in range(i + 1, j + 1):
                g = math.gcd(g, a[k])
            if abs(g - ai) <= T:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([7], 0),
        ([7], 100),
        ([5, 5], 0),
        ([5, 5], 1),
        ([12, 18, 24, 30], 6),
        ([12, 18, 24, 30], 5),
        ([12, 18, 24, 30], 12),
        ([1, 1, 1, 1], 0),
        ([1, 2, 3, 4, 5], 0),
        ([2, 4, 8, 16], 0),
        ([6, 10, 15], 5),
        ([9, 15, 21], 6),
        ([100, 100, 100], 0),
        ([10 ** 9, 10 ** 9], 0),
        ([10 ** 9, 1], 10 ** 9),
        ([10 ** 9, 2], 10 ** 9),
        ([8, 12, 18, 20], 4),
        ([8, 12, 18, 20], 7),
        ([7, 14, 21, 28], 7),
        ([7, 14, 21, 28], 6),
        ([3, 6, 9, 12, 15], 3),
        ([3, 6, 9, 12, 15], 2),
        ([20, 30, 40, 50], 10),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(1, 12) for _ in range(n)]
        T = rng.randint(0, 12)
        cases.append((a, T))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(1, 10 ** 9) for _ in range(n)]
        T = rng.randint(0, 10 ** 9)
        cases.append((a, T))
    return cases
