import math

SPEC = '''
prefix_gcd_residue_count(values, mod, residues)

Given a list `values` of n positive integers, compute the prefix gcd array
`g[i] = gcd(values[0], ..., values[i])` for i = 0, ..., n-1.
Let `residues` be a list of integers. Return the number of triples `(i, j, k)`
with `0 <= i < j < k < n` such that `g[i]`, `g[j]`, and `g[k]` are pairwise
distinct and all three values `g[i] % mod`, `g[j] % mod`, and `g[k] % mod` are
present in `residues`.

Rules:
- `mod` is a prime. `residues` contains distinct integers in `[0, mod)`.
- `values` may contain repeated values; the prefix gcd array is nonincreasing.
- Return a single integer.
- Input size limits: `0 <= n <= 1000`, `1 <= values[i] <= 10**9`, `mod > 10**6`
  and prime, and `0 <= len(residues) <= 100`. A solution must handle the
  largest inputs in about one second.
- Worked example: `prefix_gcd_residue_count([60, 30, 15, 5], 1000003, [60, 30, 15]) == 1`.
  The prefix gcds are `[60, 30, 15, 5]`; only the triple `(0, 1, 2)` has distinct
  prefix gcds whose residues are all in `[60, 30, 15]`.
'''

ENTRY = "prefix_gcd_residue_count"

def brute(values, mod, residues):
    g = []
    cur = 0
    for x in values:
        cur = math.gcd(cur, x)
        g.append(cur)
    res = set(residues)
    n = len(g)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                gi, gj, gk = g[i], g[j], g[k]
                if gi == gj or gj == gk or gi == gk:
                    continue
                if gi % mod in res and gj % mod in res and gk % mod in res:
                    count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], 1000003, [0]),
        ([1], 1000003, [1]),
        ([7, 7, 7], 1000003, [7]),
        ([60, 30, 15, 5], 1000003, [60, 30, 15]),
        ([60, 30, 15, 5], 1000003, []),
        ([60, 30, 15, 5], 1000003, [60, 30, 15, 5]),
        ([2, 4, 8, 16], 1000003, [2, 4, 8, 16]),
        ([10**9, 10**9 + 1], 1000003, [1]),
        ([1, 1, 1, 1, 1], 1000003, [1]),
        ([12, 18, 30], 1000003, [6, 12]),
        ([30, 12, 18], 1000003, [6, 12, 18, 30]),
        ([6, 9, 15], 1000003, [3, 6, 9, 15]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        values = [rng.randint(1, 20) for _ in range(n)]
        residues = list(rng.sample(range(0, 21), rng.randint(0, 4)))
        tuples.append((values, 1000003, residues))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        values = [rng.randint(1, 10**9) for _ in range(1000)]
        tuples.append((values, 1000003, list(range(0, 100))))
    return tuples
