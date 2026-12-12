import random

SPEC = '''
sparse_convolution_root_count(p, poly_a, poly_b) -> int

p is a prime. A sparse polynomial over F_p is a list of [degree, coefficient] pairs, sorted by increasing degree, with unique nonnegative integer degrees, coefficients in [0, p-1], and no zero coefficients.

Compute the sparse convolution of poly_a and poly_b over F_p: multiply the polynomials, add like terms modulo p, and drop terms whose coefficient becomes 0 mod p.

Return the number of residues r in the representative interval [0, p-1] such that the convolved polynomial evaluated at r modulo p equals 0 modulo p.

Input size limits: p up to 1,000,000,007; each input polynomial has degree at most 1,500 and at most 200 terms; the convolved polynomial has degree at most 3,000. The solution must handle the largest sizes in about a second.

Worked example:
sparse_convolution_root_count(5, [[0, 1], [1, 2]], [[0, 3], [1, 1]])
The convolution is [[0, 3], [1, 2], [2, 2]], i.e. 3 + 2x + 2x^2 mod 5. Its only root in [0, 4] is x = 2, so the return value is 1.
'''

ENTRY = "sparse_convolution_root_count"


def _eval_sparse(poly, x, p):
    acc = 0
    for d, c in poly:
        acc = (acc + c * pow(x, d, p)) % p
    return acc


def _convolve(poly_a, poly_b, p):
    acc = {}
    for da, ca in poly_a:
        for db, cb in poly_b:
            e = da + db
            c = (ca * cb) % p
            acc[e] = (acc.get(e, 0) + c) % p
    return [[e, c] for e, c in sorted(acc.items()) if c % p != 0]


def brute(p, poly_a, poly_b):
    conv = _convolve(poly_a, poly_b, p)
    count = 0
    for r in range(p):
        if _eval_sparse(conv, r, p) == 0:
            count += 1
    return count


def _rand_poly(rng, p, max_deg, max_terms):
    n = rng.randint(0, max_terms)
    if n == 0:
        return []
    degs = sorted(rng.sample(range(max_deg + 1), n))
    return [[d, rng.randint(1, p - 1)] for d in degs]


def gen_small(rng):
    tuples = [
        (2, [], [(0, 1)]),
        (2, [(0, 1)], []),
        (2, [], []),
        (2, [(0, 1)], [(0, 1)]),
        (2, [(0, 1), (1, 1)], [(0, 1), (1, 1)]),
        (3, [(0, 1)], [(0, 2)]),
        (5, [(0, 1), (1, 2)], [(0, 3), (1, 1)]),
        (5, [(0, 1)], [(0, 1)]),
        (7, [(0, 1), (1, 1), (2, 1)], [(0, 1), (2, 1)]),
        (11, [(0, 1), (1, 2), (2, 3)], [(0, 4), (1, 5)]),
        (13, [(0, 1), (3, 1)], [(0, 1), (3, 1)]),
        (2, [(0, 1), (2, 1)], [(1, 1), (3, 1)]),
        (3, [(0, 1), (1, 2)], [(0, 2), (1, 1)]),
        (5, [(0, 2), (1, 3)], [(0, 4), (2, 1)]),
        (7, [(0, 3), (2, 5)], [(1, 2), (3, 4)]),
    ]
    primes = [2, 3, 5, 7, 11, 13]
    while len(tuples) < 25:
        p = rng.choice(primes)
        a = _rand_poly(rng, p, 3, 3)
        b = _rand_poly(rng, p, 3, 3)
        tuples.append((p, a, b))
    return tuples


def _rand_large_poly(rng, p, max_deg=1500, max_terms=200):
    n = rng.randint(50, max_terms)
    degs = sorted(rng.sample(range(max_deg + 1), n))
    return [[d, rng.randint(1, p - 1)] for d in degs]


def gen_large(rng):
    tuples = []
    for _ in range(3):
        p = 1_000_000_007
        a = _rand_large_poly(rng, p)
        b = _rand_large_poly(rng, p)
        tuples.append((p, a, b))
    return tuples
