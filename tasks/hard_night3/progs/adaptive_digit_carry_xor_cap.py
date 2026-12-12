SPEC = '''
adaptive_digit_carry_xor_cap(n, m, C)

Count integers x with 0 <= x < 10^n such that:
  1. the sum of the decimal digits of x is divisible by m;
  2. the digitwise xor of the decimal digits of x is at most C.

Digitwise xor means bitwise xor of the decimal digits of x. Leading zeros in an n-digit padded representation do not change the digit sum or the xor. The integer 0 is included when it satisfies the conditions.

Return a single integer: the number of such x.

Input limits:
  - n is an integer with 1 <= n <= 60;
  - m is an integer with 1 <= m <= 12;
  - C is an integer with 0 <= C <= 15.

The solution must handle the largest sizes in about one second.

Worked example:
  adaptive_digit_carry_xor_cap(1, 1, 15) == 10
  because every digit 0-9 has digit sum divisible by 1 and digitwise xor at most 15.
'''

ENTRY = "adaptive_digit_carry_xor_cap"

def brute(n, m, C):
    total = 0
    for x in range(10 ** n):
        digits = [int(d) for d in str(x)]
        digit_sum = sum(digits)
        digit_xor = 0
        for d in digits:
            digit_xor ^= d
        if digit_sum % m == 0 and digit_xor <= C:
            total += 1
    return total

def gen_small(rng):
    return [
        (1, 1, 0),
        (1, 1, 15),
        (1, 2, 0),
        (1, 3, 0),
        (1, 9, 15),
        (1, 10, 5),
        (2, 1, 0),
        (2, 1, 15),
        (2, 2, 3),
        (2, 3, 0),
        (2, 3, 15),
        (2, 4, 7),
        (2, 5, 1),
        (2, 6, 9),
        (2, 7, 4),
        (2, 8, 12),
        (2, 9, 2),
        (2, 10, 6),
        (2, 11, 8),
        (2, 12, 15),
        (3, 2, 0),
        (3, 3, 5),
        (3, 4, 10),
        (3, 5, 3),
        (3, 6, 7),
        (3, 7, 11),
        (3, 8, 14),
        (3, 9, 6),
        (3, 10, 13),
        (3, 11, 2),
        (3, 12, 9),
    ]

def gen_large(rng):
    return [
        (60, 12, 15),
        (60, 7, 4),
        (50, 9, 0),
    ]
