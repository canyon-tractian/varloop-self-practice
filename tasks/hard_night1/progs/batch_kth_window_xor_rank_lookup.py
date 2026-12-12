SPEC = '''batch_kth_window_xor_rank_lookup(a, k, queries)

Given a nonempty or empty integer array `a`, an integer window size `k`, and a list of 0-based query indices `queries`, return a list of the same length as `queries`.

For each query index `i`, consider every window `a[j:j+k]` whose start `j` moves upward from `i`, i.e. `j = i, i+1, ..., len(a)-k`. Compute the bitwise XOR of each such window. Let `S_i` be the multiset of those window xors, counting duplicates with multiplicity. If `len(S_i) >= k`, append the `k`th smallest value of `S_i` using 1-based rank `k`; otherwise append `None`.

Rules:
- `a` contains `n` integers, `0 <= n <= 200000`.
- `k` is an integer with `1 <= k <= 5`.
- `queries` has length `m`, `0 <= m <= 20000`; every query index is a valid 0-based index `0 <= i < n`.
- Array values are nonnegative integers less than `2**20`.
- The result list has exactly `len(queries)` entries.
- XOR is bitwise XOR. The `k`th smallest uses rank `k`, not rank `len(S_i)`.
- The solution must handle the largest allowed sizes in about one second.

Worked example:
`a = [1, 2, 3, 4]`, `k = 2`, `queries = [0, 1, 2]`.
- Query `0`: windows are `[1,2] -> 3`, `[2,3] -> 1`, `[3,4] -> 7`; the 2nd smallest is `3`.
- Query `1`: windows are `[2,3] -> 1`, `[3,4] -> 7`; the 2nd smallest is `7`.
- Query `2`: only `[3,4] -> 7` exists, fewer than `k = 2` windows; append `None`.
Return `[3, 7, None]`.
'''

ENTRY = "batch_kth_window_xor_rank_lookup"

def brute(a, k, queries):
    n = len(a)
    out = []
    for i in queries:
        if not isinstance(i, int) or i < 0 or i >= n:
            out.append(None)
            continue
        vals = []
        for j in range(i, n - k + 1):
            x = 0
            for t in range(k):
                x ^= a[j + t]
            vals.append(x)
        if len(vals) >= k:
            vals.sort()
            out.append(vals[k - 1])
        else:
            out.append(None)
    return out

def gen_small(rng):
    tuples = [
        ([], 1, []),
        ([], 2, []),
        ([], 5, []),
        ([5], 1, [0]),
        ([5], 2, [0]),
        ([5], 5, [0]),
        ([7], 1, [0, 0]),
        ([1, 2, 3, 4], 2, [0, 1, 2]),
        ([1, 2, 3, 4], 2, [0, 0, 1]),
        ([0, 0, 0, 0], 2, [0, 1, 2, 3]),
        ([1, 1, 1, 1], 2, [0, 1, 2, 3]),
        ([(1 << 20) - 1, (1 << 20) - 1, 0], 2, [0, 1, 2]),
        ([5, 1, 4, 2], 1, [0, 1, 2, 3]),
        ([1, 2, 3, 4, 5], 3, [0, 1, 2, 3]),
        ([9, 9, 9, 9, 9], 3, [0, 1, 2, 3, 4]),
        ([3, 6, 5, 1, 4], 4, [0, 1, 2]),
        ([8, 4, 2, 1], 5, [0, 1, 2, 3]),
        ([2, 3, 1, 2, 3, 1], 2, [0, 2, 4, 5]),
        ([10, 20, 30, 40, 50, 60], 2, [5, 4, 3, 2, 1, 0]),
        ([1, 2, 3, 4, 5, 6, 7], 5, [0, 1, 2, 3]),
        ([0, 1, 0, 1, 0, 1], 2, [0, 1, 2, 3, 4, 5]),
        ([15, 7, 11, 13, 5], 3, [0, 2, 4]),
        ([2, 2, 2, 2, 2, 2], 4, [0, 1, 2, 3, 4, 5]),
        ([6, 3, 5, 1, 4, 2], 2, [0, 1, 2, 3, 4, 5]),
        ([1, 3, 5, 7, 9, 11, 13], 6, [0, 1]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        k = rng.randint(1, 4)
        a = [rng.randint(0, 15) for _ in range(n)]
        if n == 0:
            queries = []
        else:
            queries = [rng.randrange(n) for _ in range(rng.randint(0, 4))]
        tuples.append((a, k, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for k in (5, 3, 2):
        n = 200000
        m = 20000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        queries = [rng.randrange(n) for _ in range(m)]
        tuples.append((a, k, queries))
    return tuples
