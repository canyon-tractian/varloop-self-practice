SPEC = '''
window_xor_rank_selection_batch(a, queries)

Given a binary array `a` of length `n` (each element is 0 or 1) and a list of queries `(l, r, k)`, return a list with one integer per query, in the same order.

For a query, consider every subarray `a[i:j+1]` with `l <= i <= j <= r`. Define the XOR of that subarray as the XOR of the 0-based indices of the positions `p` in `[i, j]` where `a[p] == 1`; the XOR of an empty set is 0. Let `m` be the number of such subarrays, `m = (r-l+1)*(r-l+2)//2`. `k` is 1-based and `1 <= k <= m`. Return the kth smallest XOR value among all subarrays in the window.

Input limits: `0 <= n <= 4000`, at most 25 queries per call, `0 <= l <= r < n`, and `1 <= k <= m`. The largest cases are `n = 4000` with 25 queries; a good solution finishes all three large cases in about a second.

Worked example:
`a = [1, 0, 1]`, `queries = [(0, 2, 1), (0, 2, 4), (0, 2, 6)]`
Subarray XORs are: `(0,0):0`, `(0,1):0`, `(0,2):2`, `(1,1):0`, `(1,2):2`, `(2,2):2`.
Sorted values: `[0, 0, 0, 2, 2, 2]`.
Return: `[0, 2, 2]`.
'''

ENTRY = "window_xor_rank_selection_batch"

def brute(a, queries):
    out = []
    for l, r, k in queries:
        vals = []
        for i in range(l, r + 1):
            x = 0
            for j in range(i, r + 1):
                if a[j]:
                    x ^= j
                vals.append(x)
        vals.sort()
        out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 1)]),
        ([1], [(0, 0, 1)]),
        ([0, 1], [(0, 1, 1), (0, 1, 2), (0, 1, 3)]),
        ([1, 0], [(0, 1, 1), (0, 1, 2), (0, 1, 3)]),
        ([1, 0, 1], [(0, 2, 1), (0, 2, 4), (0, 2, 6)]),
        ([1, 1, 1], [(0, 2, 1), (0, 2, 4), (0, 2, 6)]),
        ([0, 0, 0], [(0, 2, 1), (0, 2, 6)]),
        ([1, 0, 0, 1], [(0, 3, 1), (0, 3, 10)]),
        ([1, 1, 0, 1], [(0, 3, 1), (0, 3, 10)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 1) for _ in range(n)]
        queries = []
        if n:
            for _ in range(rng.randint(1, 3)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                m = (r - l + 1) * (r - l + 2) // 2
                k = rng.randint(1, m)
                queries.append((l, r, k))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 4000
        a = [rng.randint(0, 1) for _ in range(n)]
        queries = []
        for _ in range(25):
            l = 0
            r = n - 1
            m = (r - l + 1) * (r - l + 2) // 2
            k = rng.randint(1, m)
            queries.append((l, r, k))
        cases.append((a, queries))
    return cases
