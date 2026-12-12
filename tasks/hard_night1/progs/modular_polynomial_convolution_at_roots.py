import random

SPEC = '''
modular_polynomial_convolution_at_roots(a, b, modulus, roots)

Compute the modular polynomial product of two coefficient lists and evaluate it at many points.

Inputs:
- a: list of nonnegative integers, coefficients of the first polynomial in low-to-high order.
- b: list of nonnegative integers, coefficients of the second polynomial in low-to-high order.
- modulus: positive integer. All arithmetic is modulo modulus.
- roots: list of integers. Only each root modulo modulus matters.

Rules:
- Reduce every coefficient modulo modulus before convolution.
- Compute c, the coefficient list of the product polynomial modulo modulus, low-to-high.
- For each root r in roots, in the same order, compute c(r) modulo modulus.
- Return a list of integers, one residue per root, each in [0, modulus).
- If a or b is empty, c is empty and every evaluation is 0 modulo modulus.
- If roots is empty, return [].

Input size limits:
- len(a) and len(b) are at most 15000.
- len(roots) is at most 15000.
- modulus is a prime integer between 2^31 and 2^32.
- Coefficients are nonnegative integers up to 10^18.
- Roots are integers with absolute value up to 10^18.
- The solution must handle the largest sizes in about one second.

Worked example:
modular_polynomial_convolution_at_roots([1, 2], [3, 4], 10, [2, 5])
returns [5, 3]
because the product modulo 10 is [3, 0, 8], and
3 + 0*r + 8*r^2 modulo 10 is 5 at r=2 and 3 at r=5.
'''

ENTRY = "modular_polynomial_convolution_at_roots"

def brute(a, b, modulus, roots):
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    c = [0] * (len(a) + len(b))
    for i, ai in enumerate(a):
        ai %= modulus
        for j, bj in enumerate(b):
            bj %= modulus
            c[i + j] = (c[i + j] + ai * bj) % modulus
    out = []
    for r in roots:
        r %= modulus
        val = 0
        for coeff in reversed(c):
            val = (val * r + coeff) % modulus
        out.append(val)
    return out

def gen_small(rng):
    mods = [1, 2, 3, 5, 7, 10, 13, 97, 1000]
    tuples = [
        ([], [], 7, [1, 2]),
        ([], [1, 2, 3], 5, [0, 1, 9]),
        ([4, 5], [], 11, [3, -2]),
        ([1], [1], 1, [0, 5, 100]),
        ([7], [8], 2, [0, 1, -1]),
        ([10, 20, 30], [1, 1], 10, [0, 1, 2, 3]),
        ([123456789], [987654321], 97, [0, 1, 96, 100]),
        ([0, 0, 0], [0, 0], 13, [5, 6, 7]),
        ([5], [6], 1000, []),
        ([9, 9], [9, 9], 3, [1, 2, 3, 4]),
        ([2, 4, 6, 8], [1, 2, 3], 7, [-1, 0, 1, 8]),
        ([1, 1, 1, 1], [1, 1, 1, 1], 5, [2, 4, 6]),
        ([1000000000000000000], [1], 1000003 if False else 1000003, [1]),
        ([2, 3, 5, 7, 11], [13, 17], 101, [0, 1, 100]),
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1], 2, [0, 1, 2, 3, 4]),
    ]
    while len(tuples) < 30:
        m = rng.choice(mods)
        la = rng.randint(0, 4)
        lb = rng.randint(0, 4)
        a = [rng.randint(0, 50) for _ in range(la)]
        b = [rng.randint(0, 50) for _ in range(lb)]
        roots = [rng.randint(-3, 12) for _ in range(rng.randint(0, 5))]
        tuples.append((a, b, m, roots))
    return tuples[:30]

def gen_large(rng):
    modulus = 998244353
    n = 15000
    result = []
    for _ in range(3):
        a = [rng.randint(0, modulus - 1) for _ in range(n)]
        b = [rng.randint(0, modulus - 1) for _ in range(n)]
        roots = [rng.randint(0, modulus - 1) for _ in range(n)]
        result.append((a, b, modulus, roots))
    return result
