import random

SPEC = '''
coprime_convolution_range_count(p, coeffs, L, R)

Given a prime p, four coefficients coeffs = [c0, c1, c2, c3] modulo p, and integers 0 <= L <= R <= 10**18, return the number of integers x with L <= x <= R such that

(c0 + c1*(x mod p) + c2*(x mod p)**2 + c3*(x mod p)**3) % p == 0.

Here x mod p is the least nonnegative residue. The congruence is over the finite field modulo p.

Input limits: p is a prime at most 1_000_003; 0 <= c_i < p; 0 <= L <= R <= 10**18. The solution must handle the largest inputs in about one second.

Worked example: coprime_convolution_range_count(5, [1, 1, 1, 1], 0, 9) == 6.
'''

ENTRY = "coprime_convolution_range_count"

def brute(p, coeffs, L, R):
    total = 0
    for x in range(L, R + 1):
        r = x % p
        acc = 0
        for i, c in enumerate(coeffs):
            acc = (acc + c * pow(r, i, p)) % p
        if acc == 0:
            total += 1
    return total

def gen_small(rng):
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    tuples = [
        (2, [1, 1, 1, 1], 0, 1),
        (2, [0, 0, 0, 0], 0, 5),
        (2, [1, 0, 0, 0], 0, 5),
        (2, [1, 0, 0, 0], 0, 0),
        (3, [1, 1, 1, 1], 0, 8),
        (5, [1, 1, 1, 1], 0, 9),
        (5, [0, 0, 0, 0], 0, 10),
        (5, [1, 0, 0, 0], 0, 10),
        (5, [1, 1, 1, 1], 4, 4),
        (5, [1, 1, 1, 1], 0, 0),
        (5, [0, 0, 0, 0], 10, 10),
        (7, [1, 2, 3, 4], 0, 20),
        (11, [5, 4, 3, 2], 0, 30),
        (13, [0, 1, 0, 0], 0, 20),
        (17, [1, 1, 1, 1], 0, 16),
        (19, [2, 3, 4, 5], 0, 25),
        (23, [1, 2, 3, 4], 0, 30),
        (29, [3, 2, 1, 0], 0, 35),
        (31, [1, 1, 1, 1], 0, 31),
        (37, [1, 0, 1, 0], 0, 40),
        (41, [1, 2, 3, 4], 0, 50),
        (43, [5, 4, 3, 2], 0, 50),
        (47, [1, 1, 1, 1], 0, 60),
        (53, [2, 2, 2, 2], 0, 55),
        (59, [1, 3, 5, 7], 0, 70),
        (61, [1, 1, 1, 1], 0, 61),
        (67, [1, 2, 3, 4], 0, 80),
        (71, [3, 1, 4, 1], 0, 90),
        (73, [1, 1, 1, 1], 0, 73),
        (79, [2, 7, 1, 8], 0, 80),
        (83, [1, 4, 1, 5], 0, 100),
        (89, [9, 7, 9, 9], 0, 90),
        (97, [1, 2, 3, 4], 0, 100),
        (999983, [1, 2, 3, 4], 10**18, 10**18),
        (999983, [0, 0, 0, 0], 10**18, 10**18),
    ]
    for _ in range(12):
        p = rng.choice(small_primes)
        coeffs = [rng.randrange(p) for _ in range(4)]
        L = rng.randrange(0, 20)
        R = L + rng.randrange(0, 30)
        tuples.append((p, coeffs, L, R))
    return tuples

def gen_large(rng):
    p = 999983
    tuples = []
    for i in range(3):
        coeffs = [rng.randrange(p) for _ in range(4)]
        L = 10**18 - (10**12 + i * 10**9) - rng.randrange(10**8)
        R = 10**18
        tuples.append((p, coeffs, L, R))
    return tuples
