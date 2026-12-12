SPEC = '''persistent_fenwick_range_add_kth_query(a, queries)
Given a static array a of n integers and a sequence of q operations, return the kth smallest value in each dynamic range for every rank query, in query order.

Operations are tuples:
- ('add', l, r, delta): add delta to every element a[i] for l <= i <= r, using 0-based inclusive indices.
- ('kth', l, r, k): ask for the kth smallest value among the current values a[i] for l <= i <= r, with 1-based k.

All indices are 0-based inclusive, l <= r, and 1 <= k <= r-l+1. delta may be negative. Values may be negative.

Return a list of integers, one per 'kth' operation, in the order those operations appear.

Limits: 1 <= n <= 200000, 1 <= q <= 200000, |delta| <= 10^9, |a[i]| <= 10^9. A solution must handle the largest cases in about one second.

Worked example: a = [5, 1, 4, 2], queries = [('add', 0, 2, 10), ('kth', 0, 3, 2), ('kth', 1, 2, 1)].
After the add, the array is [15, 11, 14, 2].
The kth query on range 0..3 with k=2 returns 11.
The kth query on range 1..2 with k=1 returns 11.
Return [11, 11].
'''

ENTRY = "persistent_fenwick_range_add_kth_query"

def brute(a, queries):
    cur = list(a)
    ans = []
    for op in queries:
        if op[0] == 'add':
            _, l, r, delta = op
            for i in range(l, r + 1):
                cur[i] += delta
        elif op[0] == 'kth':
            _, l, r, k = op
            vals = cur[l:r + 1]
            vals.sort()
            ans.append(vals[k - 1])
        else:
            raise ValueError('unknown operation')
    return ans

def gen_small(rng):
    tuples = [
        ([7], [('kth', 0, 0, 1)]),
        ([5, 1, 4, 2], [('add', 0, 2, 10), ('kth', 0, 3, 2), ('kth', 1, 2, 1)]),
        ([3, 3, 3], [('kth', 0, 2, 2)]),
        ([-5, 10, -5], [('kth', 0, 2, 2)]),
        ([1, 2, 3, 4, 5], [('add', 1, 3, 100), ('kth', 0, 4, 3)]),
        ([0], [('add', 0, 0, -100), ('kth', 0, 0, 1)]),
        ([9, 8, 7, 6, 5], [('add', 0, 4, 1), ('kth', 0, 4, 5)]),
        ([2, 2, 2, 2], [('add', 0, 1, 5), ('kth', 0, 3, 3)]),
        ([100, -100, 50], [('add', 0, 2, -50), ('kth', 0, 2, 2)]),
        ([-1000000000, 1000000000, 0], [('add', 0, 1, 2000000000), ('kth', 0, 2, 1)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        q = rng.randint(1, 8)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if not queries or rng.random() < 0.45:
                queries.append(('add', l, r, rng.randint(-10, 10)))
            else:
                k = rng.randint(1, r - l + 1)
                queries.append(('kth', l, r, k))
        tuples.append((a, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        q = 200000
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                queries.append(('add', l, r, rng.randint(-1000000000, 1000000000)))
            else:
                k = rng.randint(1, r - l + 1)
                queries.append(('kth', l, r, k))
        queries[-1] = ('kth', 0, n - 1, 1)
        tuples.append((a, queries))
    return tuples
