SPEC = '''
xor_rank_batch_sqrt(a, queries)

Given a list `a` of `n` nonnegative integers and a list `queries` of `q` query tuples `(l, r, x, rel)`, return a list of `q` integers: for each query, count how many positions `i` with `l <= i <= r` satisfy `(a[i] xor a[i+1] xor ... xor a[r]) rel x`.

Rules:
- Indices are 0-based and inclusive.
- `rel` is one of `'eq'`, `'lt'`, `'le'`, `'gt'`, `'ge'`.
- `a[i]` and `x` are nonnegative integers less than `2**31`.
- `0 <= l <= r < n`.
- Return exactly one integer per query, in query order.
- Input size limits: `n <= 20000`, `q <= 20000`. The solution must handle the largest sizes in about a second.

Worked example:
`a = [1, 2, 4, 8]`
`queries = [(0, 3, 15, 'eq'), (0, 3, 14, 'le'), (1, 3, 12, 'eq')]`
Segment xors from each position to `3` are: `i=0 -> 15`, `i=1 -> 14`, `i=2 -> 12`, `i=3 -> 8`.
Output: `[1, 3, 1]`.
'''

ENTRY = "xor_rank_batch_sqrt"

def brute(a, queries):
    out = []
    for l, r, x, rel in queries:
        cnt = 0
        for i in range(l, r + 1):
            s = 0
            for j in range(i, r + 1):
                s ^= a[j]
            if rel == 'eq':
                ok = (s == x)
            elif rel == 'lt':
                ok = (s < x)
            elif rel == 'le':
                ok = (s <= x)
            elif rel == 'gt':
                ok = (s > x)
            elif rel == 'ge':
                ok = (s >= x)
            else:
                raise ValueError("bad rel")
            if ok:
                cnt += 1
        out.append(cnt)
    return out

def gen_small(rng):
    tuples = [
        ([], []),
        ([5], [(0, 0, 5, 'eq')]),
        ([5], [(0, 0, 4, 'lt')]),
        ([5], [(0, 0, 5, 'le')]),
        ([5], [(0, 0, 5, 'ge')]),
        ([5], [(0, 0, 6, 'gt')]),
        ([3, 5], [(0, 1, 6, 'eq')]),
        ([3, 5], [(0, 1, 6, 'lt')]),
        ([3, 5], [(0, 1, 6, 'le')]),
        ([3, 5], [(0, 1, 6, 'gt')]),
        ([3, 5], [(0, 1, 6, 'ge')]),
        ([7, 7, 7], [(0, 2, 0, 'eq')]),
        ([7, 7, 7], [(0, 2, 0, 'lt')]),
        ([7, 7, 7], [(0, 2, 1, 'lt')]),
        ([1, 2, 4, 8], [(0, 3, 15, 'eq')]),
        ([1, 2, 4, 8], [(0, 3, 15, 'le')]),
        ([1, 2, 4, 8], [(0, 3, 15, 'gt')]),
        ([0, 0, 0], [(0, 2, 0, 'eq')]),
        ([0, 0, 0], [(0, 2, 0, 'lt')]),
        ([2**31 - 1, 2**31 - 1], [(0, 1, 0, 'eq')]),
        ([2**31 - 1, 2**31 - 1], [(0, 1, 2**31 - 1, 'eq')]),
        ([9, 3, 9, 3], [(0, 3, 9, 'eq')]),
        ([9, 3, 9, 3], [(0, 3, 10, 'eq')]),
        ([9, 3, 9, 3], [(0, 3, 3, 'eq')]),
        ([9, 3, 9, 3], [(0, 3, 0, 'eq')]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 15)
            rel = rng.choice(['eq', 'lt', 'le', 'gt', 'ge'])
            queries.append((l, r, x, rel))
        tuples.append((a, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        q = 20000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 2**31 - 1)
            rel = rng.choice(['eq', 'lt', 'le', 'gt', 'ge'])
            queries.append((l, r, x, rel))
        tuples.append((a, queries))
    return tuples
