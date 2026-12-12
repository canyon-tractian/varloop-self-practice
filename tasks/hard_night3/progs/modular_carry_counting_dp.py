import random

SPEC = '''
modular_carry_counting_dp(N, p, target)

Count the positive integers x with 1 <= x <= N such that, when x is written in decimal
and doubled digit-by-digit from the units position upward, the sum of the carries
generated at each decimal position is congruent to target modulo p.

Formally, let the decimal digits of x be d_{L-1} ... d_1 d_0, with d_{L-1} != 0.
Set c_0 = 0. For i = 0, ..., L-1, compute t_i = 2*d_i + c_i, set
c_{i+1} = 1 if t_i >= 10 else 0, and add c_{i+1} to the carry sum. The final carry
c_L is included. Return the number of x in [1, N] for which carry_sum(x) % p == target.

Rules:
- N is an integer with 1 <= N <= 999999999999999999.
- p is an integer with 2 <= p <= 1000.
- target is an integer with 0 <= target < p.
- Leading zeros are forbidden in the decimal representation of x.
- The solution must handle the largest sizes in about one second.

Worked example:
modular_carry_counting_dp(10, 2, 1) == 5
'''

ENTRY = "modular_carry_counting_dp"


def brute(N, p, target):
    total = 0
    for x in range(1, N + 1):
        digits = str(x)[::-1]
        carry = 0
        carry_sum = 0
        for ch in digits:
            d = ord(ch) - ord('0')
            t = 2 * d + carry
            carry = 1 if t >= 10 else 0
            carry_sum += carry
        if carry_sum % p == target:
            total += 1
    return total


def gen_small(rng):
    return [
        (1, 2, 0),
        (1, 2, 1),
        (2, 2, 0),
        (4, 2, 0),
        (5, 2, 1),
        (9, 2, 1),
        (9, 2, 0),
        (10, 2, 0),
        (10, 2, 1),
        (11, 2, 0),
        (19, 2, 1),
        (20, 2, 0),
        (99, 2, 0),
        (99, 2, 1),
        (100, 2, 0),
        (100, 3, 0),
        (100, 3, 1),
        (100, 3, 2),
        (123, 5, 0),
        (123, 5, 1),
        (123, 5, 2),
        (123, 5, 3),
        (123, 5, 4),
        (200, 7, 6),
        (999, 10, 9),
        (1000, 11, 5),
    ]


def gen_large(rng):
    return [
        (999999999999999999, 1000, 999),
        (123456789012345678, 997, 123),
        (999999999999999999, 2, 1),
    ]
