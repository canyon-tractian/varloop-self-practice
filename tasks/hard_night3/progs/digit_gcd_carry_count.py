import math
import itertools

SPEC = '''
digit_gcd_carry_count(n, lo, hi, forbidden_gcd, carry_quota)

Count n-digit integers x whose every digit d_i satisfies lo <= d_i <= hi and d_1 != 0. Let g be the gcd of all digits of x (zeros do not affect the gcd). Exclude x if g % forbidden_gcd == 0. Let y be the integer obtained by reversing the digit string of x (leading zeros are dropped). Count carries in the ordinary addition x + y, including a final carry beyond the most significant digit, and keep x only if that carry count equals carry_quota. Return the number of such integers.

Limits: 1 <= n <= 200; 0 <= lo <= hi <= 9; forbidden_gcd is a positive integer; 0 <= carry_quota <= n. The solution must handle n=200, lo=1, hi=9 in about a second.

Worked example: digit_gcd_carry_count(1, 1, 9, 10, 0) == 4. For a one-digit x, y=x and x+y carries only when x>=5; forbidden_gcd=10 excludes nothing, so x=1,2,3,4 remain.
'''

ENTRY = "digit_gcd_carry_count"

def brute(n, lo, hi, forbidden_gcd, carry_quota):
    if n < 1 or lo > hi or carry_quota < 0 or carry_quota > n:
        return 0
    digits = list(range(lo, hi + 1))
    count = 0
    for combo in itertools.product(digits, repeat=n):
        if combo[0] == 0:
            continue
        g = 0
        for d in combo:
            g = math.gcd(g, d)
        if g % forbidden_gcd == 0:
            continue
        carry = 0
        carries = 0
        for i in range(n):
            s = combo[n - 1 - i] + combo[i] + carry
            if s >= 10:
                carries += 1
                carry = 1
            else:
                carry = 0
        if carries == carry_quota:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (1, 1, 9, 10, 0),
        (1, 1, 9, 10, 1),
        (1, 1, 9, 2, 0),
        (1, 1, 9, 2, 1),
        (1, 0, 9, 1, 0),
        (1, 0, 0, 1, 0),
        (2, 1, 2, 3, 0),
        (2, 1, 2, 3, 1),
        (2, 0, 9, 2, 1),
        (3, 1, 2, 2, 0),
        (3, 1, 2, 2, 1),
        (3, 1, 2, 2, 2),
        (3, 0, 9, 1, 0),
        (2, 5, 9, 5, 1),
        (1, 5, 9, 10, 1),
        (2, 1, 9, 1, 0),
        (3, 1, 9, 3, 2),
        (2, 1, 9, 2, 2),
        (1, 1, 9, 3, 0),
        (2, 2, 8, 4, 0),
        (3, 2, 7, 5, 1),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 3)
        lo = rng.randint(0, 2)
        hi = rng.randint(lo, min(9, lo + 2))
        forbidden = rng.randint(1, 4)
        quota = rng.randint(0, n)
        tuples.append((n, lo, hi, forbidden, quota))
    return tuples

def gen_large(rng):
    return [
        (200, 1, 9, 2, 100),
        (200, 1, 9, 3, 137),
        (200, 0, 9, 5, 0),
    ]
