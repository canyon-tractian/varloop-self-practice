SPEC = '''
offline_xor_rank_selection_batch(a, queries)

Given an integer array a of length n and offline queries (l, r, k), where l and r are 0-based inclusive indices into a and k is a 1-based rank, return a list of integers in the same order as queries.

For each query (l, r, k):
- Consider the subarray a[l:r+1].
- Let m be the kth smallest element of that subarray.
- Return m XOR (r - l + 1), where XOR is bitwise XOR on nonnegative integers.

Rules:
- 0 <= a[i] < 2^20.
- 0 <= l <= r < n.
- 1 <= k <= r - l + 1.
- The return value is a list of length len(queries).
- All queries are known in advance; the solution must handle the largest sizes in about a second.
- Input size limits: n <= 20000 and len(queries) <= 20000.

Worked example:
a = [5, 1, 4, 1]
queries = [(0, 3, 2), (1, 2, 1)]
For (0, 3, 2): sorted subarray is [1, 1, 4, 5], the 2nd smallest is 1, and 1 XOR 4 = 5.
For (1, 2, 1): sorted subarray is [1, 4], the 1st smallest is 1, and 1 XOR 2 = 3.
Return [5, 3].
'''

ENTRY = "offline_xor_rank_selection_batch"

def brute(a, queries):
    out = []
    for l, r, k in queries:
        sub = a[l:r + 1]
        m = sorted(sub)[k - 1]
        out.append(m ^ (r - l + 1))
    return out

def gen_small(rng):
    tuples = [
        ([], []),
        ([7], [(0, 0, 1)]),
        ([0], [(0, 0, 1)]),
        ([2 ** 20 - 1], [(0, 0, 1)]),
        ([3, 3, 3], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([5, 1, 4, 1], [(0, 3, 2), (1, 2, 1)]),
        ([0, 0, 0, 0], [(0, 3, 4)]),
        ([10, 20, 30, 40], [(0, 3, 1), (0, 3, 4)]),
        ([1, 2, 3, 4, 5], [(0, 4, 3)]),
        ([9, 9, 8], [(0, 2, 2)]),
        ([2, 1], [(0, 1, 1), (0, 1, 2)]),
        ([6], [(0, 0, 1)]),
        ([1, 2], [(0, 1, 2)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = 0 if n == 0 else rng.randint(0, 5)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        tuples.append((a, queries))
    return tuples

def gen_large(rng):
    n = 20000
    q = 20000

    def make_queries():
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        return queries

    a1 = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
    a2 = [12345] * n
    a3 = list(range(n))
    return [(a1, make_queries()), (a2, make_queries()), (a3, make_queries())]
