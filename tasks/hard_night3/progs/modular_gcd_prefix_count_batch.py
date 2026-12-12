import random
import math

SPEC = '''
modular_gcd_prefix_count_batch(a, queries, p)

Input:
- a: list of n positive integers, 1 <= n <= 300000, 1 <= a_i <= 1000000000.
- p: a prime, 2 <= p <= 1000000.
- queries: list of m tuples (l, r, field, value), 1 <= l <= r <= n,
  field in {"gcd", "pcount", "index"}, and 0 <= value < p.

For a prefix i (1-based), define:
- g_i = gcd(a_1, ..., a_i)
- c_i = number of j <= i such that p divides a_j
- signature s_i = (g_i mod p, c_i mod p, i mod p)

For each query, return the number of prefixes i with l <= i <= r such that
the requested signature field equals value. The field order is:
- "gcd" -> first component
- "pcount" -> second component
- "index" -> third component

Return a list of m integers, one per query, in query order.

Limits: n up to 300000, m up to 5000, p up to 1000000.
The solution must handle the largest sizes in about a second.

Worked example:
a = [6, 10, 15, 30]
p = 5
queries = [(1, 4, "gcd", 1), (1, 4, "pcount", 0), (1, 4, "index", 1)]
returns [3, 1, 1]
'''

ENTRY = "modular_gcd_prefix_count_batch"

def brute(a, queries, p):
    n = len(a)
    gs = []
    cs = []
    g = 0
    c = 0
    for x in a:
        g = math.gcd(g, x)
        if x % p == 0:
            c += 1
        gs.append(g % p)
        cs.append(c % p)

    field_index = {"gcd": 0, "pcount": 1, "index": 2}
    out = []
    for l, r, field, value in queries:
        cnt = 0
        fi = field_index[field]
        for i in range(l, r + 1):
            sig = (gs[i - 1], cs[i - 1], i % p)
            if sig[fi] == value:
                cnt += 1
        out.append(cnt)
    return out

def gen_small(rng):
    primes = [2, 3, 5, 7, 11, 13]
    cases = [
        ([], [], 2),
        ([5], [(1, 1, "gcd", 0)], 5),
        ([7], [(1, 1, "pcount", 0)], 7),
        ([1], [(1, 1, "index", 1)], 2),
        ([2, 4, 8], [(1, 3, "gcd", 0)], 2),
        ([3, 9, 15], [(1, 3, "pcount", 1)], 3),
        ([4, 6], [(1, 2, "index", 2)], 5),
        ([10, 20], [(1, 2, "pcount", 1)], 5),
        ([2, 3, 5], [(1, 3, "gcd", 1)], 7),
        ([6, 10, 15], [(1, 3, "gcd", 1), (1, 3, "pcount", 0)], 5),
        ([9, 12, 18], [(1, 3, "index", 3)], 3),
        ([8, 12, 20], [(1, 3, "pcount", 2)], 2),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        a = [rng.randint(1, 20) for _ in range(n)]
        p = rng.choice(primes)
        queries = []
        for _ in range(rng.randint(0, 3)):
            if n == 0:
                break
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            field = rng.choice(["gcd", "pcount", "index"])
            value = rng.randint(0, p - 1)
            queries.append((l, r, field, value))
        cases.append((a, queries, p))
    return cases

def gen_large(rng):
    p = 999983
    cases = []
    for _ in range(3):
        n = 300000
        a = [rng.randint(1, 100000) for _ in range(n)]
        queries = []
        for _ in range(5000):
            field = rng.choice(["gcd", "pcount", "index"])
            value = rng.randint(0, p - 1)
            queries.append((1, n, field, value))
        cases.append((a, queries, p))
    return cases
