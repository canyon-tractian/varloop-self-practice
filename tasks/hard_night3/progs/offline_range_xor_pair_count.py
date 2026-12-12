SPEC = '''
offline_range_xor_pair_count(a, queries)

Given a list a of nonnegative integers and a list queries of triples (l, r, x), count pairs i <= j within the inclusive 0-based range [l, r] such that a[i] ^ a[j] == x, where ^ is bitwise xor.

Return a list of integers, one per query, in the same order as queries.

Rules:
- 0 <= n <= 15000 and 0 <= len(queries) <= 15000.
- Every a[i] and every x is an integer in [0, 63].
- Every query satisfies 0 <= l <= r < n.
- Pairs are unordered by position but ordered by index: i <= j.
- If n == 0, return [].
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3, 1]
queries = [(0, 3, 3), (0, 3, 0), (0, 1, 3)]
return [2, 1, 1]
'''

ENTRY = "offline_range_xor_pair_count"

def brute(a, queries):
    out = []
    n = len(a)
    for l, r, x in queries:
        cnt = 0
        for i in range(l, r + 1):
            for j in range(i, r + 1):
                if (a[i] ^ a[j]) == x:
                    cnt += 1
        out.append(cnt)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 0, 5)]),
        ([5], [(0, 0, 0)]),
        ([0], [(0, 0, 0)]),
        ([7, 7], [(0, 1, 0)]),
        ([7, 7], [(0, 1, 7)]),
        ([1, 2, 3], [(0, 2, 3)]),
        ([1, 2, 3], [(0, 2, 1)]),
        ([0, 0, 0], [(0, 2, 0)]),
        ([63, 63], [(0, 1, 0)]),
        ([63, 0], [(0, 1, 63)]),
        ([5, 5, 5, 5], [(0, 3, 0)]),
        ([1, 1, 2], [(0, 2, 3)]),
        ([2, 3, 1], [(0, 2, 0)]),
        ([4, 4, 4], [(0, 2, 4)]),
        ([9, 9, 9, 9, 9], [(0, 4, 0)]),
        ([3, 6, 5], [(0, 2, 7)]),
        ([1, 3, 2], [(0, 2, 0)]),
        ([2, 3], [(0, 1, 1)]),
        ([2, 3], [(0, 1, 5)]),
        ([0, 1, 2, 3], [(0, 3, 3)]),
        ([1, 2, 3, 0], [(0, 3, 3)]),
        ([5, 5, 6], [(0, 2, 3)]),
        ([8, 8, 9], [(0, 2, 1)]),
        ([1, 2, 3, 1], [(0, 3, 3), (0, 3, 0), (0, 1, 3)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 7)
            queries.append((l, r, x))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 15000
        q = 15000
        a = [rng.randint(0, 63) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 63)
            queries.append((l, r, x))
        cases.append((a, queries))
    return cases
