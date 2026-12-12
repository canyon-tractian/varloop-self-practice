import bisect

SPEC = '''
range_median_xor_quantile_batch(a, queries)

Given a list `a` of n integers and a list `queries` of triples `(l, r, q)`,
where `0 <= l <= r < n` and `1 <= q <= r - l + 1`, process each query
independently.

For query `(l, r, q)`:
- take the subarray `b = a[l:r+1]`;
- sort `b` ascending;
- let `x` be the qth smallest element of `b`, using 1-based q;
- let `rank` be the number of elements in `b` that are <= x;
- append `x XOR rank` to the answer.

Return a list of integers, one answer per query, in query order.

Input limits:
- `0 <= n <= 100000`;
- `0 <= len(queries) <= 20000`;
- values in `a` are integers from `0` to `10**9`;
- for every query, `0 <= l <= r < n` and `1 <= q <= r - l + 1`.

The solution must handle the largest sizes in about a second.

Worked example:
`a = [1, 2, 2, 3]`
`queries = [(0, 3, 2), (0, 3, 1)]`
For `(0, 3, 2)`: sorted subarray is `[1, 2, 2, 3]`, `x = 2`, `rank = 3`, so answer is `2 ^ 3 = 1`.
For `(0, 3, 1)`: `x = 1`, `rank = 1`, so answer is `1 ^ 1 = 0`.
Return `[1, 0]`.
'''

ENTRY = "range_median_xor_quantile_batch"

def brute(a, queries):
    out = []
    for l, r, q in queries:
        b = sorted(a[l:r + 1])
        x = b[q - 1]
        rank = bisect.bisect_right(b, x)
        out.append(x ^ rank)
    return out

def gen_small(rng):
    tuples = [
        ([], []),
        ([5], [(0, 0, 1)]),
        ([1, 2, 2, 3], [(0, 3, 2), (0, 3, 1)]),
        ([7, 7, 7], [(0, 2, 2)]),
        ([0, 10 ** 9], [(0, 1, 1), (0, 1, 2)]),
        ([3, 1, 2], [(0, 2, 2)]),
        ([5, 5, 1], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([2, 2, 2, 2], [(0, 3, 4)]),
        ([9], [(0, 0, 1)]),
        ([4, 1, 4, 2], [(0, 3, 2), (0, 3, 3)]),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 6)
        a = [rng.choice([0, 1, 2, 2, 3, 4, 10 ** 9]) for _ in range(n)]
        m = rng.randint(1, 4)
        queries = []
        for _ in range(m):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            q = rng.randint(1, r - l + 1)
            queries.append((l, r, q))
        tuples.append((a, queries))
    return tuples

def gen_large(rng):
    tuples = []
    n = 100000
    q_count = 20000
    for _ in range(3):
        a = [rng.randrange(0, 10 ** 9 + 1) for _ in range(n)]
        queries = []
        for _ in range(q_count):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            q = rng.randint(1, r - l + 1)
            queries.append((l, r, q))
        tuples.append((a, queries))
    return tuples
