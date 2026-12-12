import random

SPEC = '''
modular_convolution_root_count_batch(p, polys, queries)

p is an odd prime. polys is a list of exactly two sparse polynomials. Each sparse polynomial is a list of [exponent, coefficient] pairs. Exponents are 0 or 1. Coefficients are integers reduced modulo p. Each polynomial has at least one nonzero coefficient and at most two terms.

Compute the product C of the two polynomials over F_p. A root is a distinct r in {0, 1, ..., p-1} such that C(r) == 0 mod p. Multiplicity is ignored.

For r >= 0, let s be the binary representation of r without leading zeros. For i = 1..len(s), let P_i = int(s[:i], 2). The prefix xor of r is P_1 xor P_2 xor ... xor P_len(s). For r = 0, s = "0" and prefix_xor(r) = 0.

Return a list with one integer for each query in queries: for query t, the number of distinct roots r of C such that prefix_xor(r) == t.

Input size limits: 3 <= p <= 1000000007; each polynomial has at most two terms; queries has at most 1000 integers. A correct solution must handle the largest allowed inputs in about a second.

Worked example:
p = 7
polys = [[[1, 1], [0, 1]], [[1, 1], [0, 2]]]
queries = [6, 4, 0]
The product is (x + 1)(x + 2) mod 7, with roots r = 5 and r = 6.
prefix_xor(5): s = "101", P_i = 1, 2, 5, so prefix_xor(5) = 1 xor 2 xor 5 = 6.
prefix_xor(6): s = "110", P_i = 1, 3, 6, so prefix_xor(6) = 1 xor 3 xor 6 = 4.
Return [1, 1, 0].
'''

ENTRY = "modular_convolution_root_count_batch"

def brute(p, polys, queries):
    def poly_eval(poly, x, mod):
        total = 0
        for exp, coeff in poly:
            total = (total + (coeff % mod) * pow(x, exp, mod)) % mod
        return total

    def poly_mul(a, b, mod):
        d = {}
        for e1, c1 in a:
            for e2, c2 in b:
                key = e1 + e2
                d[key] = (d.get(key, 0) + (c1 % mod) * (c2 % mod)) % mod
        return [(e, c) for e, c in d.items() if c % mod != 0]

    def prefix_xor(r):
        s = bin(r)[2:]
        acc = 0
        for i in range(1, len(s) + 1):
            acc ^= int(s[:i], 2)
        return acc

    prod = [(0, 1)]
    for poly in polys:
        prod = poly_mul(prod, poly, p)

    counts = [0] * len(queries)
    for r in range(p):
        if poly_eval(prod, r, p) == 0:
            px = prefix_xor(r)
            for i, t in enumerate(queries):
                if px == t:
                    counts[i] += 1
    return counts

def gen_small(rng):
    tuples = []
    edge_cases = [
        (3, [[[0, 1]], [[0, 2]]], []),
        (5, [[[1, 1], [0, 4]], [[0, 2]]], [0]),
        (5, [[[1, 1], [0, 4]], [[1, 1], [0, 4]]], [1, 0]),
        (7, [[[1, 1], [0, 1]], [[1, 1], [0, 2]]], [6, 4, 0]),
        (11, [[[0, 3]], [[0, 4]]], [0, 1, 2, 3]),
        (13, [[[1, 5], [0, 7]], [[1, 2], [0, 3]]], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]),
        (17, [[[1, 1], [0, 1]], [[1, 1], [0, 1]]], [0, 1, 2]),
        (19, [[[1, 1], [0, 18]], [[1, 1], [0, 18]]], [0, 1]),
        (23, [[[1, 1], [0, 1]], [[1, 1], [0, 1]]], [0, 1, 2]),
        (29, [[[1, 1], [0, 28]], [[1, 1], [0, 28]]], [0]),
    ]
    tuples.extend(edge_cases)
    for _ in range(30):
        p = rng.choice([3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
        polys = []
        for _ in range(2):
            terms = []
            if rng.random() < 0.35:
                terms.append([0, rng.randrange(1, p)])
            else:
                terms.append([1, rng.randrange(1, p)])
                if rng.random() < 0.5:
                    terms.append([0, rng.randrange(1, p)])
            polys.append(terms)
        queries = [rng.randrange(0, 32) for _ in range(rng.randrange(0, 5))]
        tuples.append((p, polys, queries))
    return tuples

def gen_large(rng):
    p = 1000000007
    tuples = []
    for _ in range(3):
        polys = []
        for _ in range(2):
            a = rng.randrange(1, p)
            b = rng.randrange(0, p)
            polys.append([[1, a], [0, b]])
        queries = [rng.randrange(0, 1 << 30) for _ in range(50)]
        tuples.append((p, polys, queries))
    return tuples
