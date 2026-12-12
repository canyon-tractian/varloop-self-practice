SPEC = '''
lps_array_xor_batch_query(a, lps, queries)

Given a list `a` of n integers and its prefix-function-like array `lps`, answer batch queries.

Definitions:
- `lps[i]` is the length of the longest proper prefix of `a[:i+1]` that is also a suffix of `a[:i+1]`.
- A position `i` is a border position when `lps[i] > 0`.
- Each query is a tuple `(l, r)` with `0 <= l <= r < n`, inclusive.
- For a query, consider only border positions `i` in `[l, r]`. Return the minimum value of `a[i]` over those positions. If there is no border position in the range, return `-1`.

Return a list of integers, one per query, in the same order as `queries`.

Limits:
- `1 <= n <= 200000`
- `0 <= len(queries) <= 100000`
- `0 <= a[i] < 2**31`
- `lps` is valid for `a`.
- The solution must handle the largest sizes in about one second.

Worked example:
lps_array_xor_batch_query([5, 3, 5, 3, 5], [0, 0, 1, 2, 3], [(0, 4), (0, 1), (2, 3)])
returns [3, -1, 3]
'''

ENTRY = "lps_array_xor_batch_query"

def brute(a, lps, queries):
    result = []
    for l, r in queries:
        best = None
        for i in range(l, r + 1):
            if lps[i] > 0:
                value = a[i]
                if best is None or value < best:
                    best = value
        result.append(-1 if best is None else best)
    return result

def gen_small(rng):
    cases = [
        ([5, 3, 5, 3, 5], [0, 0, 1, 2, 3], [(0, 4), (0, 1), (2, 3)]),
        ([9], [0], [(0, 0)]),
        ([9], [0], []),
        ([7, 7], [0, 1], [(0, 1), (1, 1), (0, 0)]),
        ([5, 5, 5], [0, 1, 2], [(0, 2), (1, 2), (0, 0)]),
        ([2 ** 31 - 1, 0], [0, 0], [(0, 1)]),
        ([0, 0], [0, 1], [(0, 1)]),
        ([4, 1, 4, 1, 4], [0, 0, 1, 2, 3], [(0, 4), (2, 4), (0, 2)]),
        ([1, 2, 3, 4, 5], [0, 0, 0, 0, 0], [(0, 4)]),
        ([3, 3, 3, 3], [0, 1, 2, 3], [(0, 3), (1, 3), (0, 2)]),
        ([8, 8, 1, 8, 8], [0, 1, 0, 1, 2], [(0, 4), (0, 1), (3, 4)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 7)
        a = [rng.randint(0, 20) for _ in range(n)]
        lps = [0] * n
        j = 0
        for i in range(n):
            while j > 0 and a[i] != a[j]:
                j = lps[j - 1]
            if a[i] == a[j]:
                j += 1
            lps[i] = j
        queries = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        cases.append((a, lps, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        lps = [0] * n
        j = 0
        for i in range(n):
            while j > 0 and a[i] != a[j]:
                j = lps[j - 1]
            if a[i] == a[j]:
                j += 1
            lps[i] = j
        queries = []
        for _ in range(100000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        cases.append((a, lps, queries))
    return cases
