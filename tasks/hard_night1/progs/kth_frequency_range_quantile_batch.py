import random

SPEC = '''
kth_frequency_range_quantile_batch(a, req, queries)

Given:
- a: a list of n integers.
- req: a list of m distinct integers, the requested values.
- queries: a list of q tuples (l, k), where 0 <= l < n and 1 <= k <= m.

For each query (l, k):
- Consider the suffix S = a[l:].
- Let U be the sorted list of distinct values in S.
- Let P be the list of requested values v in req such that v occurs in S.
- For v in P, define rank(v) as the 1-based position of v in U, i.e. the number of distinct values in S that are <= v.
- Return the kth smallest rank(v) over v in P. If k > len(P), return -1.

Return a list of q integers, one answer per query, in query order.

Limits:
- 0 <= n <= 20000
- 0 <= m <= 1000
- 0 <= q <= 20000
- integer values are in [-1000000, 1000000]
- req contains distinct integers
- a solution must handle the largest sizes in about one second

Worked example:
a = [3, 1, 2, 1]
req = [1, 2, 3]
queries = [(0, 1), (0, 2), (0, 3), (0, 4), (1, 1), (1, 2)]
returns [1, 2, 3, -1, 1, 2]
'''

ENTRY = "kth_frequency_range_quantile_batch"


def brute(a, req, queries):
    answers = []
    for l, k in queries:
        suffix = a[l:]
        unique = sorted(set(suffix))
        rank_of = {v: i + 1 for i, v in enumerate(unique)}
        present = set(suffix)
        ranks = [rank_of[v] for v in req if v in present]
        ranks.sort()
        if k <= len(ranks):
            answers.append(ranks[k - 1])
        else:
            answers.append(-1)
    return answers


def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], [5], [(0, 1)]),
        ([5], [5], [(0, 2)]),
        ([5], [6], [(0, 1)]),
        ([1, 2], [], [(0, 1)]),
        ([3, 1, 2], [1, 2, 3], [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([3, 1, 2], [1, 2, 3], [(1, 1), (1, 2), (1, 3)]),
        ([2, 2, 2], [2], [(0, 1), (0, 2)]),
        ([7, 7, 1, 7], [1, 7], [(0, 1), (0, 2), (0, 3)]),
        ([9, 8, 7, 6, 5], [9, 5], [(0, 1), (0, 2), (1, 1), (3, 1)]),
        ([1, 1, 2, 2, 3, 3], [1, 2, 3], [(0, 1), (0, 2), (0, 3)]),
        ([-5, 0, 5], [-5, 0, 5], [(0, 1), (0, 2), (0, 3)]),
        ([10, -10, 10, -10], [10, -10], [(0, 1), (0, 2), (1, 1), (1, 2)]),
        ([4], [4], [(0, 1)]),
        ([4, 4, 4, 4], [4], [(0, 1), (2, 1), (3, 1)]),
        ([1, 2, 3, 4, 5], [2, 4], [(0, 1), (0, 2), (1, 1), (2, 1), (3, 1), (4, 1)]),
        ([5, 4, 3, 2, 1], [1, 5], [(0, 1), (0, 2), (4, 1)]),
        ([2, 1, 2, 1], [1, 2], [(0, 1), (0, 2), (1, 1), (1, 2), (2, 1), (2, 2)]),
        ([8, 8, 8, 1, 1, 1], [8, 1], [(0, 1), (0, 2), (3, 1), (3, 2)]),
        ([1, 2, 2, 1], [1, 2], [(0, 1), (0, 2), (1, 1), (1, 2)]),
        ([6, 6, 6, 6, 6], [6, 7], [(0, 1), (0, 2), (4, 1), (4, 2)]),
    ]
    for _ in range(15):
        n = rng.randint(1, 6)
        a = [rng.randint(-3, 3) for _ in range(n)]
        req = list(rng.sample(range(-3, 4), rng.randint(0, 3)))
        queries = []
        for _ in range(rng.randint(0, 5)):
            l = rng.randint(0, n - 1)
            k = rng.randint(1, max(1, len(req) + 1))
            queries.append((l, k))
        cases.append((a, req, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        m = 1000
        q = 20000
        a = [rng.randint(-1000000, 1000000) for _ in range(n)]
        req = list(rng.sample(range(-1000000, 1000001), m))
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            k = rng.randint(1, m)
            queries.append((l, k))
        cases.append((a, req, queries))
    return cases
