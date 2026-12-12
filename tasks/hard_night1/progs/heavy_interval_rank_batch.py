SPEC = '''heavy_interval_rank_batch(A, queries)

A is a list of n integers. queries is a list of triples (l, r, k), where 0 <= l <= r < n, 1 <= k <= r - l + 1, and k <= 12. For each query, consider the multiset S = A[l:r+1]. Let top be the k largest elements of S, counted with multiplicity, sorted in nonincreasing order. For an element x, its rank in S is 1 + |{y in S : y > x}|; ties receive the same rank. Return a list with one entry per query, in query order. Each entry is the list of ranks of the elements of top, in the same nonincreasing order as top. Equal top values produce equal consecutive ranks. If queries is empty, return [].

Limits: 0 <= n <= 120000; 0 <= len(queries) <= 120000; values of A are integers in [-1000000000, 1000000000]; k <= 12. The solution must handle the largest inputs in about one second.

Worked example: A = [5, 9, 9, 1, 7], queries = [(0, 4, 2), (1, 3, 2), (4, 4, 1)]. For (0, 4, 2), top = [9, 9], ranks = [1, 1]. For (1, 3, 2), S = [9, 9, 1], top = [9, 9], ranks = [1, 1]. For (4, 4, 1), S = [7], top = [7], ranks = [1]. Return [[1, 1], [1, 1], [1]].'''
ENTRY = "heavy_interval_rank_batch"

def brute(A, queries):
    out = []
    for l, r, k in queries:
        S = A[l:r + 1]
        top = sorted(S, reverse=True)[:k]
        ranks = [1 + sum(1 for y in S if y > x) for x in top]
        out.append(ranks)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([42], [(0, 0, 1)]),
        ([7, 7, 7], [(0, 2, 3)]),
        ([5, 9, 9, 1, 7], [(0, 4, 2), (1, 3, 2), (4, 4, 1)]),
        ([3, 1, 2], [(0, 2, 1)]),
        ([-5, -5, 10], [(0, 2, 2)]),
        ([10, 10, 10, 1], [(0, 3, 3)]),
        ([4, 4, 4, 4, 4], [(0, 4, 5)]),
        ([1], [(0, 0, 1)]),
        ([2, 2, 1, 1], [(0, 3, 2)]),
        ([100, -100, 50], [(0, 2, 2)]),
        ([8, 8, 8, 8, 8, 8], [(0, 5, 6)]),
        ([6, 5, 4, 3, 2, 1], [(0, 5, 3)]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1], [(0, 8, 9)]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [(0, 9, 5)]),
        ([5, 5, 5, 5, 5, 5, 5, 5, 5, 5], [(0, 9, 10)]),
        ([0, 0, 0, 0, 0], [(0, 4, 1)]),
        ([-1, -2, -3, -4], [(0, 3, 4)]),
        ([7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7], [(0, 11, 12)]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [(0, 11, 12)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        A = [rng.randint(-5, 5) for _ in range(n)]
        q = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            q.append((l, r, k))
        cases.append((A, q))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        A = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        q = []
        for _ in range(120000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, min(12, r - l + 1))
            q.append((l, r, k))
        cases.append((A, q))
    return cases
