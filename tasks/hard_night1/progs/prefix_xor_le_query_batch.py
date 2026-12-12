SPEC = '''
Task: Given an array `a` of non-negative integers and a list of queries `[l, r, x]`, compute the global prefix xor `p_i = a[0] ^ a[1] ^ ... ^ a[i]` for each index `i`. For each query, count the number of indices `i` with `l <= i <= r` (0-based inclusive) such that `p_i < x`. Return a list of integers, one per query, in the same order.

Rules:
- `a` has length `n`; `0 <= n <= 200000`.
- The query list has length `q`; `0 <= q <= 200000`.
- Every query satisfies `0 <= l <= r < n`.
- Every `a[i]` satisfies `0 <= a[i] < 2^30`.
- Every query value satisfies `0 <= x <= 2^30`.
- Return exactly a list of `q` integers.
- The largest sizes must be handled in about a second.

Worked example:
`a = [3, 1, 4, 1, 5]`
`p = [3, 2, 6, 7, 2]`
`queries = [[0, 4, 4], [1, 3, 5], [2, 2, 6]]`
Returns `[3, 1, 0]`.
'''

ENTRY = "prefix_xor_le_query_batch"

def brute(a, queries):
    p = []
    acc = 0
    for v in a:
        acc ^= v
        p.append(acc)
    out = []
    for query in queries:
        l, r, x = query
        cnt = 0
        for i in range(l, r + 1):
            if p[i] < x:
                cnt += 1
        out.append(cnt)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [[0, 0, 0]]),
        ([0], [[0, 0, 1]]),
        ([5], [[0, 0, 5]]),
        ([5], [[0, 0, 6]]),
        ([3, 1, 4, 1, 5], [[0, 4, 4], [1, 3, 5], [2, 2, 6]]),
        ([7, 8, 15], [[0, 2, 8], [0, 2, 16], [1, 1, 8]]),
        ([2 ** 30 - 1, 2 ** 30 - 1], [[0, 1, 2 ** 30], [0, 1, 2 ** 30 - 1]]),
        ([1, 2, 4, 8], [[0, 3, 9], [0, 3, 8], [2, 3, 9]]),
        ([9, 9, 9], [[0, 2, 10], [0, 2, 9], [1, 1, 9]]),
        ([0, 0, 0, 0], [[0, 3, 1], [0, 3, 0]]),
        ([10, 20, 30, 40], [[0, 3, 100], [0, 3, 0], [1, 2, 30]]),
    ]
    for _ in range(18):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        if n > 0:
            q = rng.randint(0, 4)
            for _ in range(q):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(0, 20)
                queries.append([l, r, x])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        a = [rng.randint(0, 2 ** 30 - 1) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 2 ** 30)
            queries.append([l, r, x])
        cases.append((a, queries))
    return cases
