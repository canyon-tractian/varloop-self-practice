SPEC = '''
range_xor_prefix_delete_count(a, queries)

Given a nonempty-or-empty list `a` of integers and a list `queries` of inclusive integer intervals `(lo, hi)`, perform the following process.

Let `P[0] = 0` and `P[i] = a[0] ^ a[1] ^ ... ^ a[i-1]` for `1 <= i <= len(a)`.

For each query index `j` from `1` to `len(queries)`, first delete the first element of the current array. After `j` deletions the current array is `b = a[j:]`. Let `Q[0] = 0` and `Q[r] = b[0] ^ b[1] ^ ... ^ b[r-1]` for `1 <= r <= len(b)`. For a nonempty subarray `b[l:r]` with `0 <= l < r <= len(b)`, its xor-prefix value is `Q[r]`. Count subarrays whose xor-prefix value lies inside the query interval `[lo, hi]`, inclusive.

Return a list of integers, one per query, in query order.

Rules:
- `0 <= len(queries) <= len(a) <= 2500`.
- `0 <= a[i] < 2**20`.
- `0 <= lo <= hi < 2**20`.
- Subarrays are nonempty and half-open.
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 3]`, `queries = [(0, 2), (0, 3)]`
After 1 deletion, `b = [2, 3]`, `Q = [0, 2, 1]`; subarray xor-prefix values are `2, 1, 1`, so the first count is `3`.
After 2 deletions, `b = [3]`, `Q = [0, 3]`; the only subarray value is `3`, so the second count is `1`.
Return `[3, 1]`.
'''

ENTRY = "range_xor_prefix_delete_count"

def brute(a, queries):
    n = len(a)
    P = [0] * (n + 1)
    for i in range(n):
        P[i + 1] = P[i] ^ a[i]
    ans = []
    for j in range(1, len(queries) + 1):
        lo, hi = queries[j - 1]
        b = a[j:]
        m = len(b)
        Q = [0] * (m + 1)
        for r in range(1, m + 1):
            Q[r] = Q[r - 1] ^ b[r - 1]
        cnt = 0
        for r in range(1, m + 1):
            if lo <= Q[r] <= hi:
                for l in range(0, r):
                    cnt += 1
        ans.append(cnt)
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0)]),
        ([5], [(0, 10)]),
        ([5], [(6, 10)]),
        ([1, 2, 3], [(0, 2), (0, 3)]),
        ([7, 7, 7], [(0, 7), (0, 0)]),
        ([0, 0, 0], [(0, 0)]),
        ([15, 8, 4, 2, 1], [(0, 15), (1, 8), (9, 15)]),
        ([2**20 - 1], [(0, 2**20 - 1)]),
        ([2**20 - 1, 2**20 - 1], [(0, 0), (0, 2**20 - 1)]),
        ([1, 1, 1, 1], [(0, 1), (2, 3)]),
        ([3, 6, 5, 1], [(0, 7), (4, 6)]),
    ]
    for _ in range(22):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        m = rng.randint(0, n)
        queries = []
        for _ in range(m):
            lo = rng.randint(0, 15)
            hi = rng.randint(0, 15)
            if lo > hi:
                lo, hi = hi, lo
            queries.append((lo, hi))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    n = 2500
    for _ in range(3):
        a = [rng.randint(0, 2**20 - 1) for _ in range(n)]
        queries = []
        for _ in range(n):
            lo = rng.randint(0, 2**20 - 1)
            hi = rng.randint(0, 2**20 - 1)
            if lo > hi:
                lo, hi = hi, lo
            queries.append((lo, hi))
        cases.append((a, queries))
    return cases
