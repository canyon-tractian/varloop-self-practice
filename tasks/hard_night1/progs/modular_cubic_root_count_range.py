SPEC = '''
modular_cubic_root_count_range(coeffs, p, L, R)

coeffs is a list of integers of length 0 to 4. It represents a polynomial of degree at most 3 over the finite field modulo p, in descending coefficient order:
  P(x) = sum_{i=0}^{n-1} coeffs[i] * x^(n-1-i) mod p, where n = len(coeffs).
An empty coeffs list represents the zero polynomial. A one-element coeffs list represents a constant polynomial. A four-element coeffs list represents a cubic polynomial. Coefficients are interpreted modulo p and may be negative.

p is a prime with 2 <= p <= 1000000007. L and R are integers with 0 <= L <= R <= p - 1. Count the integers x in the ordinary integer interval [L, R] whose residue x mod p is a root of P modulo p. Return that count as a Python int. Count each x once, even if it is a repeated root.

Input size limits: p can be as large as 1000000007 and L, R can be as large as p - 1, so the interval can contain about 10^9 integers. The solution must handle the largest allowed inputs in about a second. coeffs has length at most 4 and coefficients have absolute value at most 10^18.

Worked example:
modular_cubic_root_count_range([1, 0, 0, 0], 5, 0, 4)
returns 1, because P(x) = x^3 mod 5 and only x = 0 in [0, 4] is a root.
'''

ENTRY = "modular_cubic_root_count_range"


def brute(coeffs, p, L, R):
    total = 0
    for x in range(L, R + 1):
        r = x % p
        n = len(coeffs)
        value = 0
        for i, a in enumerate(coeffs):
            value += (a % p) * pow(r, n - 1 - i, p)
        if value % p == 0:
            total += 1
    return total


def gen_small(rng):
    return [
        ([], 5, 0, 4),
        ([], 2, 0, 1),
        ([1], 5, 0, 4),
        ([0], 5, 0, 4),
        ([1], 2, 0, 1),
        ([0], 2, 0, 1),
        ([1, 0], 5, 0, 4),
        ([1, 1], 5, 0, 4),
        ([1, 3, 1], 5, 0, 4),
        ([1, 0, 0], 5, 0, 4),
        ([1, 0, 0, 0], 5, 0, 4),
        ([1, 1, 1, 1], 5, 0, 4),
        ([-1, 0, 0, 0], 5, 0, 4),
        ([1, 0, 0, 0], 2, 0, 1),
        ([1, 1, 1, 1], 2, 0, 1),
        ([1, 1], 2, 0, 1),
        ([1, 0, 0, 0], 7, 0, 0),
        ([1, 1], 7, 6, 6),
        ([1, 0, 0, 0], 7, 6, 6),
        ([1, 0, 0, 0], 7, 0, 6),
        ([1, 2, 3, 4], 11, 0, 10),
        ([1, 2, 3, 4], 11, 3, 7),
        ([1, 2, 3, 4], 11, 5, 5),
        ([1, 2, 3, 4], 11, 0, 0),
        ([1, 2, 3, 4], 11, 10, 10),
        ([2, 3, 4, 5], 13, 0, 12),
        ([2, 3, 4, 5], 13, 4, 8),
        ([2, 3, 4, 5], 13, 6, 6),
        ([3, 1, 4, 1], 17, 0, 16),
        ([3, 1, 4, 1], 17, 8, 9),
        ([3, 1, 4, 1], 17, 0, 0),
        ([3, 1, 4, 1], 17, 16, 16),
        ([5, 5, 5, 5], 19, 0, 18),
        ([5, 5, 5, 5], 19, 9, 9),
        ([6, 6, 6, 6], 23, 0, 22),
        ([6, 6, 6, 6], 23, 11, 11),
        ([7, 8, 9, 10], 29, 0, 28),
        ([7, 8, 9, 10], 29, 14, 14),
    ]


def gen_large(rng):
    return [
        ([123456789, 987654321, 555555555, 777777777], 1000000007, 0, 1000000006),
        ([1, 2, 3, 4], 1000000007, 123456789, 987654321),
        ([999999999, 888888888, 777777777, 666666666], 1000000007, 500000000, 600000000),
    ]
