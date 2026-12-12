import random

SPEC = '''
sparse_convolution_root_count_budget(p, poly, queries)

p is a prime. poly is a sparse list of [exponent, coefficient] pairs, with no duplicate exponents and total degree at most 2. Coefficients are taken modulo p. queries is a list of [k, c] pairs, where 1 <= k <= p - 1, 0 <= c <= p - 1, and gcd(k, p - 1) <= 5.

Return a list of integers, one per query, giving the number of x in the finite field F_p such that

    (sum(coefficient * x**exponent for exponent, coefficient in poly)) ** k == c  (mod p).

Input size limits: p may be as large as 99991; poly has at most 3 terms; queries has at most 20000 pairs. A correct solution must handle the largest inputs in about one second.

Worked example:
    p = 5
    poly = [[1, 1]]        # f(x) = x
    queries = [[2, 4]]
    returns [2]            # x = 2 and x = 3 satisfy x^2 == 4 mod 5
'''

ENTRY = "sparse_convolution_root_count_budget"


def brute(p, poly, queries):
    def f(x):
        total = 0
        for exponent, coefficient in poly:
            total = (total + (coefficient % p) * pow(x, exponent, p)) % p
        return total

    answers = []
    for k, c in queries:
        target = c % p
        count = 0
        for x in range(p):
            if pow(f(x), k, p) == target:
                count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    return [
        (5, [], [(1, 0)]),
        (5, [], [(1, 1)]),
        (5, [[0, 3]], [(2, 4)]),
        (5, [[0, 2]], [(2, 4)]),
        (5, [[0, 2]], [(2, 1)]),
        (5, [[1, 1]], [(2, 4)]),
        (5, [[1, 1]], [(2, 1)]),
        (5, [[1, 2]], [(2, 4)]),
        (5, [[2, 1]], [(2, 4)]),
        (5, [[2, 1]], [(2, 1)]),
        (7, [[1, 3]], [(3, 1)]),
        (7, [[1, 1]], [(6, 1)]),
        (7, [[1, 1]], [(6, 0)]),
        (7, [[1, 1]], [(6, 2)]),
        (11, [[1, 1]], [(5, 1)]),
        (11, [[1, 1]], [(10, 1)]),
        (11, [[1, 1]], [(10, 0)]),
        (13, [[2, 1], [1, 1]], [(2, 0)]),
        (13, [[2, 1], [1, 1]], [(2, 1)]),
        (13, [[2, 2], [1, 3], [0, 1]], [(3, 5)]),
        (17, [[1, 5], [0, 2]], [(4, 3)]),
        (5, [[0, 0]], [(1, 0)]),
        (5, [[1, 0]], [(1, 0)]),
        (7, [[1, 0], [0, 0]], [(2, 0)]),
        (11, [[2, 0], [1, 0], [0, 0]], [(3, 0)]),
        (13, [[1, 1]], [(1, 5)]),
        (17, [[1, 2]], [(2, 8)]),
        (5, [[1, 1]], [(4, 1)]),
        (7, [[1, 1]], [(3, 0)]),
        (11, [[1, 1]], [(2, 0)]),
        (13, [[1, 1]], [(2, 0)]),
    ]


def gen_large(rng):
    p = 99991
    result = []
    for _ in range(3):
        poly = []
        for exponent in (0, 1, 2):
            coefficient = rng.randrange(p)
            if coefficient != 0:
                poly.append([exponent, coefficient])
        if not poly:
            poly = [[0, 0]]
        queries = []
        for _ in range(20000):
            k = rng.choice([2, 3, 5])
            c = rng.randrange(p)
            queries.append([k, c])
        result.append((p, poly, queries))
    return result
