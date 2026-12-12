import random

SPEC = '''
digit_dp_carry_xor_count_budget(N, target, budget)

Count integers x with 1 <= x <= N such that:
1. digit xor parity: xor_val = XOR of the decimal digits of x; (xor_val & 1) == target.
2. total carry count: when x is doubled in decimal (adding x to itself), count every carry generated, including a carry out from the most significant digit. Leading zeros are not part of x.

Return the count as an int.

Rules:
- N is an integer with 0 <= N <= 10**18.
- target is 0 or 1.
- budget is a nonnegative integer. If budget is larger than the maximum possible carry count, it imposes no restriction.
- Decimal digits only; no leading zeros in x.
- The solution must handle the largest sizes in about one second.

Worked example:
digit_dp_carry_xor_count_budget(20, 0, 1) == 10
'''

ENTRY = "digit_dp_carry_xor_count_budget"


def brute(N, target, budget):
    if not isinstance(N, int) or N < 1:
        return 0
    total = 0
    for x in range(1, N + 1):
        y = x
        xor_val = 0
        while y:
            xor_val ^= y % 10
            y //= 10
        if (xor_val & 1) != target:
            continue
        y = x
        carry = 0
        carry_count = 0
        while y or carry:
            d = y % 10
            s = 2 * d + carry
            if s >= 10:
                carry_count += 1
                carry = 1
            else:
                carry = 0
            y //= 10
        if carry_count <= budget:
            total += 1
    return total


def gen_small(rng):
    return [
        (0, 0, 0),
        (0, 1, 5),
        (1, 0, 0),
        (1, 1, 0),
        (2, 0, 0),
        (3, 1, 0),
        (4, 0, 0),
        (5, 0, 0),
        (5, 1, 1),
        (6, 0, 1),
        (7, 1, 1),
        (8, 0, 1),
        (9, 1, 1),
        (9, 0, 0),
        (10, 0, 0),
        (10, 1, 0),
        (11, 0, 0),
        (12, 1, 0),
        (13, 0, 0),
        (14, 1, 0),
        (15, 0, 1),
        (16, 1, 1),
        (17, 0, 1),
        (18, 1, 1),
        (19, 0, 1),
        (20, 0, 1),
        (25, 1, 1),
        (50, 0, 2),
        (99, 1, 2),
        (100, 0, 0),
        (101, 1, 0),
        (123, 0, 1),
        (199, 1, 3),
        (200, 0, 4),
    ]


def gen_large(rng):
    return [
        (10 ** 18, 0, 18),
        (999999999999999999, 1, 0),
        (123456789012345678, 1, 9),
    ]
