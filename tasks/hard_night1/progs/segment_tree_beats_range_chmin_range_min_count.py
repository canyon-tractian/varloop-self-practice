import random

SPEC = '''
segment_tree_beats_range_chmin_range_min_count(a, queries)

Given an integer array `a` and a sequence of range operations, compute the answers to all minimum-count queries.

`a` is a list of `n` integers. `queries` is a list of tuples, each either:
- `("chmin", l, r, v)`: for every index `i` with `l <= i <= r`, replace `a[i]` by `min(a[i], v)`.
- `("min_count", l, r)`: append to the answer list the number of indices `i` with `l <= i <= r` such that `a[i]` equals the minimum value of `a[l:r+1]` at that moment.

Ranges are 0-based and inclusive. `l <= r` for every query. The function returns a list of integers containing the answers to the `"min_count"` queries, in the order they appear in `queries`. It returns nothing else.

Input limits:
- `0 <= n <= 200000`
- `0 <= len(queries) <= 200000`
- `0 <= a[i] <= 10**9`
- `0 <= v <= 10**9`
- All indices are valid.

The solution must handle the largest sizes in about one second.

Worked example:
`a = [5, 3, 5, 1]`
`queries = [("chmin", 0, 2, 4), ("min_count", 0, 2), ("chmin", 0, 2, 3), ("min_count", 0, 2), ("chmin", 0, 3, 2), ("min_count", 0, 3)]`

After the operations, the array is `[2, 2, 2, 1]`. The answers are:
- after `("chmin", 0, 2, 4)`, `min_count(0, 2)` sees `[4, 3, 4]`, minimum `3`, count `1`.
- after `("chmin", 0, 2, 3)`, `min_count(0, 2)` sees `[3, 3, 3]`, minimum `3`, count `3`.
- after `("chmin", 0, 3, 2)`, `min_count(0, 3)` sees `[2, 2, 2, 1]`, minimum `1`, count `1`.

Return value: `[1, 3, 1]`.
'''

ENTRY = "segment_tree_beats_range_chmin_range_min_count"

def brute(a, queries):
    arr = list(a)
    out = []
    for q in queries:
        if q[0] == "chmin":
            _, l, r, v = q
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        else:
            _, l, r = q
            sub = arr[l:r + 1]
            m = min(sub)
            out.append(sub.count(m))
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([7], [("min_count", 0, 0)]),
        ([7], [("chmin", 0, 0, 3), ("min_count", 0, 0)]),
        ([5, 3, 5, 1], [("chmin", 0, 2, 4), ("min_count", 0, 2), ("chmin", 0, 2, 3), ("min_count", 0, 2), ("chmin", 0, 3, 2), ("min_count", 0, 3)]),
        ([2, 2, 2], [("min_count", 0, 2)]),
        ([2, 2, 3], [("min_count", 0, 2)]),
        ([0, 10**9, 0], [("min_count", 0, 2)]),
        ([10**9, 10**9], [("chmin", 0, 1, 0), ("min_count", 0, 1)]),
        ([1, 2, 3, 4], [("chmin", 1, 2, 2), ("min_count", 0, 3)]),
        ([5, 5, 5, 5], [("chmin", 0, 3, 5), ("min_count", 0, 3)]),
        ([9, 8, 7, 6], [("chmin", 0, 3, 100), ("min_count", 0, 3)]),
        ([4, 1, 4, 1], [("min_count", 0, 3)]),
        ([4, 1, 4, 1], [("chmin", 0, 3, 2), ("min_count", 0, 3)]),
        ([3, 3, 1, 1], [("chmin", 0, 1, 1), ("min_count", 0, 3)]),
        ([8, 8, 8], [("chmin", 0, 2, 7), ("min_count", 0, 2)]),
        ([6, 5, 4, 3, 2], [("chmin", 1, 3, 10), ("min_count", 1, 3)]),
        ([6, 5, 4, 3, 2], [("chmin", 1, 3, 3), ("min_count", 1, 3)]),
        ([1, 2, 3, 4, 5], [("min_count", 1, 3)]),
        ([1, 2, 3, 4, 5], [("chmin", 1, 3, 2), ("min_count", 1, 3)]),
        ([2, 2, 2, 2], [("chmin", 0, 1, 1), ("min_count", 0, 3)]),
        ([5, 4, 3, 2, 1], [("chmin", 0, 4, 1), ("min_count", 0, 4)]),
        ([1, 2, 3, 4, 5], [("chmin", 0, 4, 0), ("min_count", 0, 4)]),
        ([10**9, 0, 10**9], [("chmin", 0, 2, 10**9), ("min_count", 0, 2)]),
        ([0, 0, 0, 0, 0], [("chmin", 0, 4, 5), ("min_count", 0, 4)]),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 5) for _ in range(n)]
        q = rng.randint(0, 6)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                queries.append(("chmin", l, r, rng.randint(0, 5)))
            else:
                queries.append(("min_count", l, r))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    n = 200000
    q = 200000
    for _ in range(3):
        a = [rng.randint(0, 10**9) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                queries.append(("chmin", l, r, rng.randint(0, 10**9)))
            else:
                queries.append(("min_count", l, r))
        cases.append((a, queries))
    return cases
