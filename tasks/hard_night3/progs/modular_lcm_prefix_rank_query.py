import math
import random

SPEC = '''
modular_lcm_prefix_rank_query(a, primes, thresholds)

Given a list `a` of n positive integers, each at most 1000, a list of distinct prime numbers `primes`, and a list of integer thresholds `thresholds`, compute for every prime p in `primes` the prefix lcm sequence

    P_p[k] = lcm(a[0], ..., a[k]) mod p,   k = 0 .. n-1

For a threshold q, define rank_p(q) as the number of prefix values P_p[k] that are strictly less than q. Return a list of length len(primes); the i-th entry is a list of length len(thresholds), giving rank_{primes[i]}(q) for each q in thresholds.

Rules:
- n may be 0.
- primes are distinct primes, each greater than 10^6 in large inputs.
- thresholds may be negative, zero, or larger than any prime modulus.
- rank_p(q) = 0 for q <= 0 and rank_p(q) = n for q >= p.
- Ties in prefix values are counted by value, not by position.
- Return exactly a list of lists of ints.

Limits: n <= 150000, len(primes) <= 4, len(thresholds) <= 50000, and each a[i] <= 1000. A correct solution must handle the largest inputs in about one second.

Worked example:
    a = [2, 3, 4, 6]
    primes = [5, 7]
    thresholds = [1, 3, 5]
    prefix lcms = [2, 6, 12, 12]
    mod 5 = [2, 1, 2, 2]
    mod 7 = [2, 6, 5, 5]
    ranks for thresholds [1, 3, 5] are [[0, 4, 4], [0, 1, 1]].
'''

ENTRY = "modular_lcm_prefix_rank_query"


def brute(a, primes, thresholds):
    n = len(a)
    out = []
    for p in primes:
        vals = []
        cur = 1
        for x in a:
            cur = math.lcm(cur, x)
            vals.append(cur % p)
        row = []
        for q in thresholds:
            row.append(sum(1 for v in vals if v < q))
        out.append(row)
    return out


def gen_small(rng):
    small_primes = [2, 3, 5, 7, 11, 13]
    tuples = [
        ([], [5], [0, 1, 2]),
        ([], [3, 5], [-1, 0, 10]),
        ([7], [11], [0, 7, 8]),
        ([1], [2], [0, 1, 2]),
        ([2, 2, 2], [5], [0, 2, 3]),
        ([3, 3], [7], [-1, 3, 4]),
        ([4, 6, 9], [5, 7], [0, 2, 5, 10]),
        ([1, 2, 3, 4, 5], [11], [0, 1, 3, 6]),
        ([6, 10, 15], [5, 7], [0, 6, 7, 16]),
        ([8, 9, 10], [13], [0, 9, 10, 11]),
        ([5, 5, 5, 5], [7], [4, 5, 6]),
        ([2, 4, 8, 16], [5], [0, 2, 4, 8, 16]),
        ([1, 1, 1, 1, 1], [3], [0, 1, 2]),
        ([12], [5], [0, 12, 13]),
        ([2, 3, 4, 5, 6, 7], [11, 13], [0, 7, 8]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(1, 12) for _ in range(n)]
        m = rng.randint(1, 3)
        primes = rng.sample(small_primes, m)
        t = [rng.randint(-1, 10) for _ in range(rng.randint(1, 5))]
        tuples.append((a, primes, t))
    return tuples


def gen_large(rng):
    primes = [131071, 524287, 2147483647]
    n = 150000
    a = [1 + ((i * 37) % 1000) for i in range(n)]
    return [
        (a, primes, list(range(0, 200001, 7))),
        (a, primes, list(range(0, 100001, 4))),
        (a, primes, list(range(0, 300001, 11))),
    ]
