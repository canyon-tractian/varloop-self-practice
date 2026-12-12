SPEC = '''
offline_kth_rank_under_xor_budget(a, queries)

You are given an integer array `a` of length `n` and a list of rank queries.
Each query is a tuple `(l, r, k, b, t)` meaning: consider the subarray
`a[l:r+1]`; keep an element `x` iff the number of set bits in the binary
representation of `x XOR b` is at most `t`; sort the kept elements ascending;
return the `k`-th kept element (1-based). If fewer than `k` elements qualify,
return `-1` for that query.

Return a list with one answer per query, in query order.

Rules:
- `0 <= n <= 200000`
- `0 <= len(queries) <= 20000`
- `0 <= l <= r < n`
- `1 <= k <= r - l + 1`
- `0 <= a[i] < 2**20`
- `0 <= b < 2**20`
- `0 <= t <= 20`
- Answers are integers; use `-1` when there are fewer than `k` qualifying elements.
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 3, 4]`
`queries = [(0, 3, 2, 1, 1)]`

For `b = 1` and `t = 1`, qualifying elements are `1` (`1 XOR 1 = 0`) and `3` (`3 XOR 1 = 2`). The 2nd smallest qualifying element is `3`, so the return value is `[3]`.
'''

ENTRY = "offline_kth_rank_under_xor_budget"

def brute(a, queries):
    def popcount(x):
        return bin(x).count("1")

    answers = []
    for l, r, k, b, t in queries:
        kept = []
        for x in a[l:r + 1]:
            if popcount(x ^ b) <= t:
                kept.append(x)
        kept.sort()
        if len(kept) < k:
            answers.append(-1)
        else:
            answers.append(kept[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 1, 0, 0)]),
        ([5], [(0, 0, 1, 0, 3)]),
        ([5], [(0, 0, 1, 0, 0)]),
        ([2, 2, 2], [(0, 2, 2, 0, 1)]),
        ([1], [(0, 0, 2, 0, 5)]),
        ([255], [(0, 0, 1, 255, 8)]),
        ([0, 5], [(0, 1, 1, 0, 0)]),
        ([3, 5], [(0, 1, 1, 0, 0)]),
        ([7, 1, 7, 2], [(0, 3, 3, 3, 1)]),
        ([9, 4, 6], [(1, 2, 1, 5, 2)]),
        ([8, 8, 8, 8], [(0, 3, 4, 8, 0)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 4)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = 0 if n == 0 else rng.randint(0, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            b = rng.randint(0, 7)
            t = rng.randint(0, 3)
            queries.append((l, r, k, b, t))
        cases.append((a, queries))
    return cases[:25]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        q = 20000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            b = rng.randint(0, (1 << 20) - 1)
            t = rng.randint(0, 20)
            queries.append((l, r, k, b, t))
        cases.append((a, queries))
    return cases
