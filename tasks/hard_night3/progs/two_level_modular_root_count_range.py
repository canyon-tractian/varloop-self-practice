import random

SPEC = '''
two_level_modular_root_count_range(p, k, q, l, r, lo, hi)

Count the integers x in the inclusive integer interval [lo, hi] such that
x^2 is congruent to r modulo n = p^k * q^l.

Rules:
- p and q are distinct odd primes.
- k and l are positive integers.
- r is any integer; it is reduced modulo n.
- lo and hi are nonnegative integers. If lo > hi, return 0.
- Return the number of integers x with lo <= x <= hi satisfying x^2 % n == r % n.
- Input limits: p, q <= 1000; 1 <= k, l <= 3; n = p^k * q^l <= 10^18; 0 <= lo <= hi <= 10^18.
- The three largest test cases must finish in about one second total.

Worked example:
two_level_modular_root_count_range(3, 1, 5, 1, 4, 1, 30) == 8
because n = 15 and the roots of x^2 == 4 mod 15 are x ≡ 2, 7, 8, 13 mod 15.
'''

ENTRY = "two_level_modular_root_count_range"

def brute(p, k, q, l, r, lo, hi):
    n = p ** k * q ** l
    rr = r % n
    if lo > hi:
        return 0
    count = 0
    for x in range(lo, hi + 1):
        if (x * x) % n == rr:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (3, 1, 5, 1, 4, 1, 30),
        (3, 1, 5, 1, 4, 10, 5),
        (3, 1, 5, 1, 4, 7, 7),
        (3, 1, 5, 1, 4, 1, 1),
        (3, 1, 5, 1, 0, 0, 0),
        (3, 1, 5, 1, 0, 1, 15),
        (3, 1, 5, 1, 1, 1, 15),
        (3, 2, 5, 1, 4, 1, 45),
        (3, 1, 5, 2, 4, 1, 75),
        (5, 1, 7, 1, 2, 1, 35),
        (5, 1, 7, 1, 4, 1, 35),
        (3, 2, 5, 2, 0, 0, 224),
        (7, 1, 11, 1, 9, 0, 77),
        (11, 1, 13, 1, 25, 0, 143),
    ]
    primes = [3, 5, 7, 11]
    while len(tuples) < 30:
        p = rng.choice(primes)
        q = rng.choice([x for x in primes if x != p])
        k = rng.randint(1, 2)
        l = rng.randint(1, 2)
        n = p ** k * q ** l
        r = rng.randint(0, n - 1)
        lo = rng.randint(0, 20)
        hi = lo + rng.randint(0, 30)
        tuples.append((p, k, q, l, r, lo, hi))
    return tuples[:30]

def gen_large(rng):
    return [
        (997, 3, 991, 3, 4, 0, 10 ** 18),
        (997, 3, 991, 3, 9, 10 ** 17, 10 ** 18),
        (997, 3, 991, 3, 0, 0, 10 ** 18),
    ]
