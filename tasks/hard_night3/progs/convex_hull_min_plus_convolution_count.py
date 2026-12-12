import random
from fractions import Fraction

SPEC = '''
convex_hull_min_plus_convolution_count(a, queries)

Given lower-envelope values a[0..n-1] (integers, 0 <= a[i] <= 10^9), define the
lower convex envelope at integer x=i as the minimum value of any affine function
f(x)=m*x+c such that f(j) >= a[j] for every integer j=0..n-1, evaluated at x=i.
Call this value L(i).

For each query [l, r] (valid: 0 <= l <= r <= n-1), return the number of lattice
points (i, j) with l <= i <= r and 0 <= j < L(i). Since L(i) may be fractional,
the number of nonnegative integers j with j < L(i) is ceil(L(i)) when L(i) > 0
and 0 otherwise.

Return a list of integers, one count per query, in the same order as queries.

Input limits: n up to 3000, number of queries up to 3000. A solution must handle
the largest inputs in about one second.

Worked example:
a = [5, 1, 5]
queries = [[0, 2]]
L(0)=5, L(1)=1, L(2)=5.
Counts: i=0 gives j=0..4 (5 points), i=1 gives j=0 (1 point), i=2 gives j=0..4 (5 points).
Return [11].
'''

ENTRY = "convex_hull_min_plus_convolution_count"


def brute(a, queries):
    n = len(a)

    def ceil_frac(x):
        if x <= 0:
            return 0
        return (x.numerator + x.denominator - 1) // x.denominator

    def lower_envelope_value(i):
        if n == 0:
            return Fraction(0, 1)
        if n == 1:
            return Fraction(a[0], 1)

        best = None

        # Constant affine function is always valid.
        const_val = Fraction(max(a), 1)
        best = const_val

        for p in range(n):
            for q in range(p + 1, n):
                slope = Fraction(a[q] - a[p], q - p)
                intercept = Fraction(a[p], 1) - slope * p

                valid = True
                for j in range(n):
                    if slope * j + intercept < Fraction(a[j], 1):
                        valid = False
                        break
                if valid:
                    candidate = slope * i + intercept
                    if best is None or candidate < best:
                        best = candidate
        return best

    counts = [ceil_frac(lower_envelope_value(i)) for i in range(n)]
    result = []
    for query in queries:
        l, r = query
        result.append(sum(counts[l:r + 1]))
    return result


def gen_small(rng):
    return [
        ([], []),
        ([0], [[0, 0]]),
        ([5], [[0, 0]]),
        ([3, 1, 3], [[0, 2]]),
        ([1, 2, 3], [[0, 2]]),
        ([3, 2, 1], [[0, 2]]),
        ([2, 2, 2], [[0, 2]]),
        ([0, 0, 0, 0], [[0, 3]]),
        ([10, 0, 10], [[0, 2]]),
        ([1, 5, 2, 5, 1], [[0, 4]]),
        ([4, 1, 4, 1, 4], [[0, 4]]),
        ([5, 4, 3, 2, 1], [[0, 4]]),
        ([1, 2, 3, 4, 5], [[0, 4]]),
        ([2, 1, 2, 1, 2], [[0, 4]]),
        ([0, 5, 0, 5, 0], [[0, 4]]),
        ([7, 7, 7, 7], [[0, 3]]),
        ([1, 1, 2, 2, 3], [[0, 4]]),
        ([3, 2, 1, 2, 3], [[0, 4]]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1], [[0, 8]]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], [[0, 8]]),
        ([5, 1, 5, 1, 5], [[0, 4], [1, 3]]),
        ([2, 2, 1, 2, 2], [[0, 4], [2, 2]]),
        ([0, 1, 0, 1, 0], [[0, 4]]),
        ([6, 3, 6, 3, 6], [[0, 4], [0, 2], [2, 4]]),
        ([4, 3, 4, 3, 4, 3], [[0, 5], [1, 4], [2, 2]]),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        a = [rng.randint(0, 10 ** 6) for _ in range(n)]
        queries = []
        for _ in range(3000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((a, queries))
    return cases
