SPEC = '''
order_first_index_gap_query(a, queries)

Given a sequence `a` of length `n` and a list of query triples `queries`, answer each query.

Definitions:
- Indices are 0-based.
- For each color value `x`, let `first[x]` be the smallest index `i` such that `a[i] == x`, and let `second[x]` be the second smallest index `j` such that `a[j] == x`.
- If `x` occurs fewer than twice, it is ignored.
- Otherwise define `gap[x] = second[x] - first[x]`.
- For a query `(l, r, k)`, consider exactly the colors `x` whose `first[x]` lies in `[l, r]`. Let `S` be the list of their gaps.
- Return the `k`-th smallest element of `S`, using 1-based indexing. If `len(S) < k`, return `-1`.

Return a list of integers, one per query, in the same order as `queries`.

Input limits:
- `0 <= n <= 20000`
- `0 <= len(queries) <= 20000`
- For each query `(l, r, k)`: `0 <= l <= r < n`, and `1 <= k <= n`.
- Colors are integers.
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 1, 3, 2, 3]`
`queries = [(0, 2, 1), (0, 2, 2), (0, 2, 3), (1, 5, 1), (1, 5, 2), (1, 5, 3), (2, 5, 1), (2, 5, 2)]`
Output:
`[2, 3, -1, 2, 3, -1, 2, -1]`
'''

ENTRY = "order_first_index_gap_query"

def brute(a, queries):
    first = {}
    second = {}
    for i, x in enumerate(a):
        if x not in first:
            first[x] = i
        elif x not in second:
            second[x] = i

    first_gap = {}
    for x, f in first.items():
        if x in second:
            first_gap[x] = second[x] - f

    out = []
    for q in queries:
        l, r, k = q
        vals = [gap for x, gap in first_gap.items() if l <= first[x] <= r]
        if len(vals) < k:
            out.append(-1)
        else:
            vals.sort()
            out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(0, 0, 1)]),
        ([1, 1], [(0, 1, 1)]),
        ([1, 2, 1, 2], [(0, 3, 1), (0, 3, 2), (0, 3, 3)]),
        ([5, 5, 5, 5], [(0, 3, 1), (0, 3, 2)]),
        ([1, 2, 3, 4], [(0, 3, 1)]),
        ([2, 1, 2, 1], [(0, 3, 1), (0, 3, 2)]),
        ([3, 3, 1, 1, 2, 2], [(0, 5, 1), (0, 5, 2), (0, 5, 3), (0, 5, 4)]),
        ([9, 9, 9, 9, 9, 9], [(0, 5, 1)]),
        ([4, 4, 4, 4], [(0, 3, 1), (0, 3, 2)]),
        ([0, 1, 2, 3, 0, 1, 2, 3], [(0, 7, 1), (0, 7, 2), (0, 7, 3), (0, 7, 4)]),
        ([8, 8, 8, 8, 8, 8, 8, 8], [(0, 7, 1), (0, 7, 2)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        a = [rng.randint(0, 3) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 4)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                k = rng.randint(1, 4)
                queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        half = n // 2
        a = list(range(half)) * 2
        rng.shuffle(a)
        queries = []
        for _ in range(20000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, half + 1)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
