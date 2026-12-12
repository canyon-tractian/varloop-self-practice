import math
import itertools

SPEC = '''
gcd_chain_depth_minimize(values)

Given a list of positive integers `values`, arrange them into a chain. Adjacent values `u` and `v` are allowed only when `gcd(u, v) == 1`. For an allowed adjacent pair, define its quotient depth as `max(u, v) // min(u, v)`. The cost of a chain is the maximum quotient depth over all adjacent pairs. Return the minimum possible cost over all valid chains. If no valid chain exists, return -1. For `len(values) < 2`, return 0.

Input guarantees: `values` is pairwise coprime, so every adjacent pair is allowed; `len(values)` is at most 2000; values are positive integers up to 30000. The solution must handle the largest inputs in about one second.

Worked example: `gcd_chain_depth_minimize([2, 5, 7])` returns `2`, because the best adjacent depths are `2` and `1`.
'''

ENTRY = "gcd_chain_depth_minimize"

def brute(values):
    vals = list(values)
    n = len(vals)
    if n < 2:
        return 0
    best = None
    for perm in itertools.permutations(vals):
        ok = True
        worst = 0
        for i in range(n - 1):
            u, v = perm[i], perm[i + 1]
            if math.gcd(u, v) != 1:
                ok = False
                break
            d = max(u, v) // min(u, v)
            if d > worst:
                worst = d
        if ok:
            if best is None or worst < best:
                best = worst
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        [],
        [1],
        [2],
        [1, 1],
        [1, 1, 1],
        [1, 2],
        [2, 3],
        [2, 3, 5],
        [2, 3, 5, 7],
        [4, 9, 25],
        [8, 9, 25],
        [2, 9, 25],
        [3, 4, 25],
        [5, 7, 11],
        [2, 3, 5, 7, 11],
        [1, 2, 3, 5, 7],
        [1, 1, 2, 3],
        [8, 27, 25],
        [16, 27, 25],
        [2, 27, 25],
        [3, 8, 25],
        [5, 8, 9],
        [7, 8, 9],
        [11, 8, 9],
        [13, 8, 9],
        [1, 8, 9, 25],
        [2, 5, 7],
        [3, 5, 7, 11],
        [4, 9, 25, 49],
        [8, 27, 125],
    ]
    return [(list(case),) for case in cases]

def gen_large(rng):
    limit = 30000
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    primes = [i for i, ok in enumerate(sieve) if ok]
    return [(primes[:2000],), (primes[:1500],), (primes[:1000],)]
