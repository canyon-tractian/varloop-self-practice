SPEC = '''
staircase_xor_prefix_rank_batch(a, queries)

Given a list `a` of `n` nonnegative integers and a list `queries` of `m` triples `(l, r, x)`, compute the prefix XORs
`p[i] = a[0] ^ a[1] ^ ... ^ a[i]` for `i = 0 .. n-1`.

For each query `(l, r, x)`, return the number of indices `i` with `l <= i <= r` such that `p[i] <= x`.

Return a list of `m` integers, one per query, in the same order as `queries`.

Rules:
- `1 <= n <= 30000`
- `1 <= m <= 30000`
- `0 <= a[i] < 2**20`
- `0 <= l <= r < n`
- `0 <= x < 2**20`
- Arguments and return values are plain Python literals.
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 3]`
`p = [1, 3, 0]`
`queries = [(0, 2, 0), (0, 2, 1), (0, 2, 3), (1, 2, 2)]`
Returns `[1, 2, 3, 1]`.
'''

ENTRY = "staircase_xor_prefix_rank_batch"

def brute(a, queries):
    p = []
    acc = 0
    for v in a:
        acc ^= v
        p.append(acc)
    out = []
    for l, r, x in queries:
        out.append(sum(1 for i in range(l, r + 1) if p[i] <= x))
    return out

def gen_small(rng):
    cases = [
        ([5], [(0, 0, 5)]),
        ([5], [(0, 0, 4), (0, 0, 5), (0, 0, 6)]),
        ([0, 0, 0], [(0, 2, 0), (0, 2, 1)]),
        ([7, 7, 7], [(0, 2, 0), (0, 2, 7)]),
        ([1, 2, 3], [(0, 2, 0), (0, 2, 1), (0, 2, 2), (0, 2, 3), (0, 2, 7)]),
        ([9, 3, 9, 3], [(0, 3, 3), (0, 3, 9), (1, 2, 3)]),
        ([4, 4, 4, 4], [(0, 3, 0), (0, 3, 4), (2, 3, 4)]),
        ([2, 6, 2, 6, 2], [(0, 4, 2), (0, 4, 6), (1, 3, 2), (1, 3, 6)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        m = rng.randint(1, 5)
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 7)
            queries.append((l, r, x))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        m = 30000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, (1 << 20) - 1)
            queries.append((l, r, x))
        cases.append((a, queries))
    return cases
