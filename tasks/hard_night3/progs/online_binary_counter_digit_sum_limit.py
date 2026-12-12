SPEC = '''online_binary_counter_digit_sum_limit(n, radix, cap)

Given n, a radix, and a digit-sum cap, count integers x in [0, 2^n - 1] whose binary increment carries produce at most cap total digit-sum delta.

Definitions:
- t(x) is the number of trailing 1s in the binary representation of x. Thus t(0) = 0 and t(2^n - 1) = n.
- s(x) is the number of 1s in the binary representation of x.
- delta(x) = s(x) + (radix - 1) * t(x).

Return the number of x in [0, 2^n - 1] such that delta(x) <= cap.

Input size limits:
- n is an integer with 0 <= n <= 2000.
- radix is an integer with 2 <= radix <= 16.
- cap is an integer with 0 <= cap <= 120.
- The solution must handle the largest sizes in about a second.

Worked example:
- online_binary_counter_digit_sum_limit(3, 2, 2) == 5.
  The qualifying x are 0, 1, 2, 4, and 6.
'''

ENTRY = "online_binary_counter_digit_sum_limit"

def brute(n, radix, cap):
    total = 0
    for x in range(1 << n):
        t = 0
        y = x
        while y & 1:
            t += 1
            y >>= 1
        s = bin(x).count('1')
        if s + (radix - 1) * t <= cap:
            total += 1
    return total

def gen_small(rng):
    return [
        (0, 2, 0),
        (0, 2, 5),
        (1, 2, 0),
        (1, 2, 1),
        (1, 2, 2),
        (2, 2, 0),
        (2, 2, 1),
        (2, 2, 2),
        (2, 2, 3),
        (3, 2, 2),
        (3, 2, 3),
        (3, 2, 4),
        (3, 3, 2),
        (4, 2, 3),
        (4, 3, 4),
        (4, 4, 5),
        (5, 2, 4),
        (5, 3, 5),
        (6, 2, 5),
        (6, 4, 6),
        (2, 2, 10),
        (3, 2, 10),
        (4, 2, 10),
        (5, 2, 10),
        (6, 2, 10),
        (1, 3, 0),
        (2, 3, 2),
        (3, 3, 3),
        (4, 3, 6),
        (5, 4, 7),
    ]

def gen_large(rng):
    return [
        (2000, 2, 120),
        (2000, 16, 120),
        (2000, 10, 80),
    ]
