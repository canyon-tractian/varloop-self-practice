SPEC = '''
persistent_trie_range_xor_query(a, queries)

You are given a list a of n nonnegative integers and a list queries of (l, r, x).
For each query, count the number of unordered pairs of indices (i, j) with l <= i <= j <= r such that a[i] ^ a[j] == x.
Indices are 0-based and inclusive. Equal indices are allowed, so a[i] ^ a[i] == 0. Duplicate values at different indices are counted separately.

Return a list of integers, one per query, in the same order as queries.

Rules:
- a has length n.
- Each query is a tuple (l, r, x) with 0 <= l <= r < n.
- 0 <= x < 2^20.
- Each a[i] is a nonnegative integer < 2^20.
- The solution must handle n <= 200000, len(queries) <= 200000, and values < 2^20 in about a second.

Worked example:
a = [1, 2, 3]
queries = [(0, 2, 1), (0, 2, 3), (0, 2, 0)]
returns [1, 1, 3]
'''

ENTRY = "persistent_trie_range_xor_query"

def brute(a, queries):
    out = []
    for l, r, x in queries:
        cnt = 0
        for i in range(l, r + 1):
            ai = a[i]
            for j in range(i, r + 1):
                if (ai ^ a[j]) == x:
                    cnt += 1
        out.append(cnt)
    return out

def gen_small(rng):
    tuples = [
        ([], []),
        ([0], [(0, 0, 0)]),
        ([0], [(0, 0, 1)]),
        ([7], [(0, 0, 7)]),
        ([7], [(0, 0, 0)]),
        ([1, 2, 3], [(0, 2, 1)]),
        ([1, 2, 3], [(0, 2, 3)]),
        ([1, 2, 3], [(0, 2, 0)]),
        ([1, 2, 3], [(0, 2, 2)]),
        ([1, 2, 3], [(0, 2, 7)]),
        ([5, 5, 5], [(0, 2, 0)]),
        ([5, 5, 5], [(0, 2, 5)]),
        ([0, 0, 0, 0], [(0, 3, 0)]),
        ([0, 0, 0, 0], [(0, 3, 1)]),
        ([8, 9, 1], [(0, 2, 1)]),
        ([8, 9, 1], [(0, 2, 9)]),
        ([8, 9, 1], [(0, 2, 8)]),
        ([15, 0, 15], [(0, 2, 15)]),
        ([15, 15, 0], [(0, 2, 15)]),
        ([3, 6, 5], [(0, 2, 7)]),
        ([3, 6, 5], [(0, 2, 5)]),
        ([3, 6, 5], [(0, 2, 6)]),
        ([3, 6, 5], [(0, 2, 3)]),
        ([3, 6, 5], [(0, 2, 0)]),
        ([1, 2, 4, 8], [(0, 3, 3)]),
        ([1, 2, 4, 8], [(0, 3, 0)]),
        ([1, 2, 4, 8], [(0, 3, 7)]),
        ([2 ** 20 - 1, 2 ** 20 - 1, 0], [(0, 2, 0)]),
        ([2 ** 20 - 1, 0, 2 ** 20 - 1], [(0, 2, 2 ** 20 - 1)]),
        ([2, 4, 6, 8, 10], [(0, 4, 12)]),
    ]
    return tuples

def gen_large(rng):
    n = 200000
    q = 200000
    limit = 2 ** 20
    out = []
    for _ in range(3):
        a = [rng.randrange(limit) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            x = rng.randrange(limit)
            queries.append((l, r, x))
        out.append((a, queries))
    return out
