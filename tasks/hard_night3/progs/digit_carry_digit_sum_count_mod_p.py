import random

SPEC = '''
digit_carry_digit_sum_count_mod_p(N, p, r, forbidden)

Count positive integers n <= N such that:
1. The decimal digit sum s(n) satisfies s(n) % p == r.
2. For every carry position of n, the digit at that position is not in the forbidden digit set.

Definitions:
- Write n in decimal without leading zeros. Let d_0 be the least significant digit, d_1 the next digit, and so on.
- Compute carries when doubling n digitwise from d_0 upward. Let c_{-1} = 0. For i = 0, 1, 2, ...:
  t_i = 2*d_i + c_{i-1}
  c_i = 1 if t_i >= 10 else 0
- A carry position is an i for which c_i == 1. The digit at that position is d_i.
- A carry out beyond the most significant digit is ignored.
- The forbidden set is a list of decimal digits that may not appear at carry positions.

Return value:
- An integer: the number of positive integers n <= N satisfying both conditions.

Input limits:
- 0 <= N <= 10^18
- 1 <= p <= 1000
- 0 <= r < p
- forbidden is a list of distinct digits from 0 to 9

The solution must handle the largest sizes in about a second.

Worked example:
digit_carry_digit_sum_count_mod_p(20, 2, 0, []) == 10
'''

ENTRY = "digit_carry_digit_sum_count_mod_p"


def brute(N, p, r, forbidden):
    F = set(forbidden)
    total = 0
    for n in range(1, N + 1):
        digits = []
        x = n
        while x:
            digits.append(x % 10)
            x //= 10

        carry = 0
        ok = True
        for i, d in enumerate(digits):
            t = 2 * d + carry
            new_carry = 1 if t >= 10 else 0
            if new_carry == 1 and d in F:
                ok = False
                break
            carry = new_carry

        if not ok:
            continue
        if sum(digits) % p == r:
            total += 1
    return total


def gen_small(rng):
    return [
        (0, 5, 0, []),
        (1, 1, 0, []),
        (1, 2, 0, []),
        (1, 2, 1, []),
        (2, 2, 0, []),
        (3, 2, 1, []),
        (5, 3, 2, []),
        (9, 3, 0, []),
        (10, 2, 0, []),
        (10, 2, 1, []),
        (11, 2, 0, []),
        (12, 2, 1, []),
        (19, 2, 0, []),
        (20, 2, 0, []),
        (20, 2, 0, [0]),
        (20, 2, 0, [2]),
        (25, 3, 1, [5]),
        (30, 2, 0, [0, 3]),
        (37, 4, 1, [7]),
        (50, 5, 0, [5]),
        (99, 5, 4, [9]),
        (100, 7, 3, [0, 5]),
        (123, 4, 2, [1, 2, 3]),
        (150, 6, 3, [1, 5, 0]),
        (200, 8, 0, [2, 0]),
        (256, 7, 5, [6, 5]),
        (300, 10, 0, [0, 3]),
        (999, 9, 8, [9]),
        (1000, 10, 5, [0]),
        (1000, 1, 0, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ]


def gen_large(rng):
    return [
        (10**18, 13, 5, [3, 7]),
        (10**18 - 1, 7, 2, [0, 5]),
        (1234567890123456789, 11, 7, [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ]
