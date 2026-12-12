SPEC = '''
sparse_prefix_xor_kth_rank(a, queries)

Given a list `a` of n non-negative integers, define the 1-based prefix xor values
`p_i = a[0] ^ a[1] ^ ... ^ a[i-1]` for `1 <= i <= n`.

`queries` is a list of `(l, r, k)` triples, where `1 <= l <= r <= n` and
`1 <= k <= r - l + 1`. For each query, consider the values `p_l, p_{l+1}, ..., p_r`,
sort them ascending, and return the kth smallest value.

Return a list of integers, one per query, in the same order as `queries`.

Limits: `0 <= n <= 100000`, `0 <= len(queries) <= 5000`,
`0 <= a[i] < 2**17`, and every `k` is valid for its interval.
The solution must handle the largest sizes in about a second.

Worked example:
`a = [1, 2, 3, 4]`
`p = [1, 3, 0, 4]`
`queries = [(1, 4, 2), (2, 3, 1)]`
Returns `[1, 0]`, because the first interval gives sorted values `[0, 1, 3, 4]`
and the second gives `[0, 3]`.
'''

ENTRY = "sparse_prefix_xor_kth_rank"

def brute(a, queries):
    p = []
    acc = 0
    for x in a:
        acc ^= x
        p.append(acc)
    out = []
    for l, r, k in queries:
        vals = sorted(p[l - 1:r])
        out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(1, 1, 1)]),
        ([0, 0, 0], [(1, 3, 2)]),
        ([1, 2, 3], [(1, 3, 1), (1, 3, 2), (1, 3, 3)]),
        ([7, 7, 7], [(1, 3, 2)]),
        ([0, 5, 5, 9], [(1, 4, 3)]),
    ]
    for _ in range(19):
        n = rng.randint(1, 8)
        a = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, (1 << 17) - 1) for _ in range(n)]
        queries = []
        for _ in range(5000):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
