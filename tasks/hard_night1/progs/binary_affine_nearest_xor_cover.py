import random

SPEC = '''
binary_affine_nearest_xor_cover(n, constraints, candidates) -> int

You are given n bits, a list of affine constraints modulo powers of two, and a list of observed candidate keys. Find the minimum Hamming weight key x in [0, 2^n) such that:
1. every constraint holds for x, and
2. x is within one bit of at least one candidate key y in candidates, i.e. Hamming distance(x, y) <= 1.

A constraint is a tuple (coeff, offset, modulus, target) and holds for x iff (coeff * x + offset) % modulus == target. modulus is a power of two.

Weight is the number of set bits of x. If no key satisfies both conditions, return -1. Otherwise return the minimum weight, not the key itself.

Limits: 1 <= n <= 64; 0 <= len(constraints) <= 200; 0 <= len(candidates) <= 5000; each modulus is a power of two no larger than 2^n; 0 <= coeff, offset, target < modulus; each candidate is an integer in [0, 2^n). A solution must handle the largest sizes in about one second.

Worked example:
binary_affine_nearest_xor_cover(3, [(1, 0, 8, 5)], [4]) == 2
Reason: the only 3-bit key satisfying x % 8 == 5 is x = 5. Hamming distance(5, 4) = 1, and weight(5) = 2. No lower-weight key can satisfy the constraint.
'''

ENTRY = "binary_affine_nearest_xor_cover"


def brute(n, constraints, candidates):
    best = None
    for x in range(1 << n):
        ok = True
        for coeff, offset, modulus, target in constraints:
            if (coeff * x + offset) % modulus != target:
                ok = False
                break
        if not ok:
            continue
        if not candidates:
            continue
        close = False
        for y in candidates:
            if bin(x ^ y).count('1') <= 1:
                close = True
                break
        if not close:
            continue
        w = bin(x).count('1')
        if best is None or w < best:
            best = w
    return -1 if best is None else best


def gen_small(rng):
    manual = [
        (1, [], [0]),
        (1, [], [1]),
        (1, [], []),
        (2, [], [0, 1]),
        (2, [], [2, 3]),
        (2, [(1, 0, 4, 0)], [0]),
        (2, [(1, 0, 4, 1)], [1]),
        (2, [(1, 0, 4, 2)], [0]),
        (2, [(1, 0, 4, 3)], [0]),
        (3, [(1, 0, 8, 5)], [4]),
        (3, [(1, 0, 8, 5)], [0]),
        (3, [(1, 0, 8, 0)], [1]),
        (3, [(1, 0, 8, 7)], [6]),
        (3, [(1, 0, 8, 7)], [0]),
        (4, [(1, 0, 16, 9)], [8]),
        (4, [(1, 0, 16, 9)], [0]),
        (4, [(1, 0, 16, 15)], [8]),
        (4, [(1, 0, 16, 15)], [7]),
        (4, [(1, 0, 16, 0)], [15]),
        (4, [(1, 0, 16, 0)], [1]),
        (3, [(2, 0, 4, 2)], [0]),
        (3, [(2, 0, 4, 0)], [0]),
        (3, [(2, 0, 4, 1)], [0]),
        (3, [(3, 1, 4, 0)], [0]),
        (3, [(3, 1, 4, 0)], [5]),
        (2, [(1, 1, 4, 0)], [3]),
        (2, [(1, 1, 4, 0)], [0]),
        (2, [(1, 2, 4, 0)], [2]),
        (1, [(1, 1, 2, 0)], [1]),
        (1, [(1, 1, 2, 0)], [0]),
        (3, [], [0, 7]),
        (3, [(1, 1, 8, 0)], [7]),
        (3, [(1, 0, 8, 0)], [0]),
    ]
    out = list(manual)
    for _ in range(12):
        n = rng.randint(1, 6)
        m = rng.randint(0, 3)
        constraints = []
        for _ in range(m):
            modulus = 1 << rng.randint(1, n)
            coeff = rng.randint(0, modulus - 1)
            offset = rng.randint(0, modulus - 1)
            target = rng.randint(0, modulus - 1)
            constraints.append((coeff, offset, modulus, target))
        k = rng.randint(0, 3)
        candidates = [rng.getrandbits(n) for _ in range(k)]
        out.append((n, constraints, candidates))
    return out


def gen_large(rng):
    mod = 1 << 64
    a_candidates = [0] + [rng.getrandbits(64) for _ in range(2999)]
    b_candidates = [32] + [rng.getrandbits(64) for _ in range(2999)]
    c_candidates = [4] + [rng.getrandbits(64) for _ in range(2999)]
    return [
        (64, [(1, 0, mod, 0)], a_candidates),
        (64, [(1, mod - 32, mod, 0)], b_candidates),
        (64, [(1, mod - 5, mod, 0)], c_candidates),
    ]
