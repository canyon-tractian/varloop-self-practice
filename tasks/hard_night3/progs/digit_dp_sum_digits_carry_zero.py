import random
import itertools

SPEC = '''
digit_dp_sum_digits_carry_zero(n, t, s, p)

Count length-n digit strings a_1...a_n, where each a_i is an integer in 0..9, such that:
1. The sum a_1+...+a_n has residue s modulo p (0 <= s < p), and
2. The number of positions i where doubling a_i produces a carry (equivalently, a_i >= 5) equals t.

Return the count modulo p.

Input limits:
- 0 <= n <= 300
- 0 <= t <= n
- 0 <= s < p
- p is a prime, p <= 31
- The solution must handle the largest sizes in about one second.

Worked example:
digit_dp_sum_digits_carry_zero(2, 1, 0, 2) == 0
Reason: exactly one digit is >= 5 and the two digits have the same parity, giving 24 strings; 24 mod 2 is 0.
'''

ENTRY = "digit_dp_sum_digits_carry_zero"

def brute(n, t, s, p):
    count = 0
    for digits in itertools.product(range(10), repeat=n):
        carry_count = sum(1 for d in digits if d >= 5)
        if carry_count != t:
            continue
        if sum(digits) % p == s:
            count += 1
    return count % p

def gen_small(rng):
    primes = [2, 3, 5, 7]
    tuples = [
        (0, 0, 0, 2),
        (1, 0, 0, 2),
        (1, 1, 1, 2),
        (1, 0, 1, 3),
        (1, 1, 2, 3),
        (2, 0, 0, 2),
        (2, 1, 0, 2),
        (2, 2, 1, 3),
        (2, 1, 2, 5),
        (3, 0, 0, 2),
        (3, 1, 1, 3),
        (3, 2, 2, 5),
        (3, 3, 6, 7),
        (2, 2, 4, 5),
        (3, 1, 4, 7),
    ]
    while len(tuples) < 30:
        n = rng.choice([0, 1, 2, 3])
        p = rng.choice(primes)
        t = rng.randrange(n + 1)
        s = rng.randrange(p)
        tuples.append((n, t, s, p))
    return tuples

def gen_large(rng):
    return [
        (300, 150, 7, 31),
        (300, 0, 0, 31),
        (300, 300, 10, 31),
    ]
