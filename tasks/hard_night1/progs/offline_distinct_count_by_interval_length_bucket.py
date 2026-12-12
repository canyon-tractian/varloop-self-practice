SPEC = '''
offline_distinct_count_by_interval_length_bucket(a, queries)

You are given an array `a` of length `n` and a list `queries` of triples `(l, r, L)`.

Positions are 1-based. The aligned `L`-blocks are the consecutive chunks obtained by starting at position 1 and taking blocks of size `L`: block 0 covers positions `1 .. L`, block 1 covers `L+1 .. 2L`, and so on; the last block may be shorter. For a query `(l, r, L)`, find every aligned `L`-block that intersects the inclusive interval `[l, r]`. Count the number of distinct values appearing anywhere in the union of those full blocks, including elements outside `[l, r]`.

Return a list of integers, one per query, in the same order as `queries`.

Constraints:
- `0 <= n <= 150000`
- `0 <= len(queries) <= 150000`
- `1 <= L <= 1000`
- `1 <= l <= r <= n`
- array values are integers
- if `n == 0`, then `queries` is empty and the return value is `[]`
- the solution must handle the largest sizes in about one second

Worked example:
`a = [5, 1, 5, 2, 1, 3]`
`queries = [(2, 5, 2), (1, 6, 3), (4, 4, 4)]`
returns `[4, 4, 3]`
'''

ENTRY = "offline_distinct_count_by_interval_length_bucket"

def brute(a, queries):
    n = len(a)
    out = []
    for l, r, L in queries:
        seen = set()
        start = 1
        while start <= n:
            end = min(start + L - 1, n)
            if end >= l and start <= r:
                for i in range(start - 1, end):
                    seen.add(a[i])
            start = end + 1
        out.append(len(seen))
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [(1, 1, 1)]),
        ([7], [(1, 1, 5)]),
        ([1, 2, 3, 4], [(1, 4, 1)]),
        ([1, 1, 1], [(1, 3, 2)]),
        ([9, 9, 9, 9], [(2, 3, 2)]),
        ([1, 2, 3, 4, 5], [(2, 4, 2)]),
        ([1, 2, 3, 4, 5], [(2, 4, 3)]),
        ([5, 5, 5, 5, 5, 5], [(1, 6, 4)]),
        ([1, 2, 1, 2], [(1, 4, 2)]),
        ([1, 2, 3, 4], [(2, 3, 4)]),
        ([1, 2, 3, 4], [(1, 1, 2)]),
        ([1, 2, 3, 4], [(4, 4, 2)]),
        ([1, 2, 3, 4], [(2, 3, 1)]),
        ([1, 2, 3, 4], [(1, 4, 3)]),
        ([1, 2, 3, 4, 5, 6, 7], [(3, 5, 3)]),
        ([1, 2, 3, 4, 5, 6, 7], [(7, 7, 3)]),
        ([1, 2, 3, 4, 5, 6, 7], [(1, 7, 5)]),
        ([1, 2, 3, 4, 5, 6, 7], [(6, 7, 5)]),
        ([1, 2, 3, 4, 5, 6, 7], [(5, 6, 5)]),
        ([1, 2, 3, 4, 5, 6, 7], [(5, 5, 5)]),
        ([1, 2, 3, 4, 5, 6, 7], [(6, 6, 5)]),
        ([1, 2, 3, 4, 5, 6, 7], [(1, 7, 7)]),
        ([1, 2, 3, 4, 5, 6, 7], [(1, 7, 8)]),
        ([1, 2, 3, 4, 5, 6, 7], [(1, 7, 2)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        a = [rng.randint(0, 3) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            L = rng.randint(1, 4)
            queries.append((l, r, L))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    n = 150000
    q = 150000
    cases = []
    for _ in range(3):
        a = [rng.randint(1, 200000) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            L = rng.randint(1, 1000)
            queries.append((l, r, L))
        cases.append((a, queries))
    return cases
