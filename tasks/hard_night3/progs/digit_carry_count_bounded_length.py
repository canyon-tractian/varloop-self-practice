import random
import itertools

SPEC = '''
digit_carry_count_bounded_length(n, allowed_digits, target)

Given a decimal length n, a nonempty list allowed_digits of distinct decimal digits 0-9, and an integer target, count strings of length n over allowed_digits whose sum of digit carries equals target.

Definition: interpret the string as an n-digit decimal number s (leading zeros allowed). Add s to the n-digit number consisting of all 9s. Process positions from least significant to most significant. If carry_in is the carry entering the current position (0 for the least significant position), then digit d at that position satisfies:

    total = d + 9 + carry_in
    carry_out = 1 if total >= 10 else 0

The carry sum is the sum of carry_out over all n positions. Return the number of length-n strings over allowed_digits whose carry sum equals target.

Input size limits: 0 <= n <= 80; allowed_digits is a nonempty subset of {0,...,9}; 0 <= target <= n. The solution must handle the largest sizes in about a second.

Worked example: digit_carry_count_bounded_length(2, [0, 9], 1) returns 1, because among the four strings over {0,9}, only "90" has carry sum 1.
'''

ENTRY = "digit_carry_count_bounded_length"


def brute(n, allowed_digits, target):
    total = 0
    for tup in itertools.product(allowed_digits, repeat=n):
        carry_in = 0
        carry_sum = 0
        for d in reversed(tup):
            s = d + 9 + carry_in
            carry_out = 1 if s >= 10 else 0
            carry_sum += carry_out
            carry_in = carry_out
        if carry_sum == target:
            total += 1
    return total


def gen_small(rng):
    return [
        (0, [0], 0),
        (1, [0], 0),
        (1, [0], 1),
        (1, [1], 0),
        (1, [1], 1),
        (1, [9], 1),
        (2, [0], 0),
        (2, [0], 1),
        (2, [1], 2),
        (2, [1], 1),
        (2, [9], 2),
        (2, [9], 1),
        (2, [0, 9], 1),
        (2, [0, 5], 1),
        (3, [0], 0),
        (3, [1], 3),
        (3, [5], 3),
        (3, [0, 1], 1),
        (3, [0, 1], 3),
        (4, [0, 9], 2),
        (4, [0, 9], 4),
        (5, [0, 1], 2),
        (5, [0, 9], 5),
        (6, [0, 5], 3),
        (6, [0, 9], 6),
        (6, [1, 2], 6),
        (4, [0, 1, 2], 2),
        (5, [0, 1, 2], 3),
    ]


def gen_large(rng):
    return [
        (80, list(range(10)), 40),
        (80, [0, 9], 40),
        (80, list(range(10)), 80),
    ]
