SPEC = '''
online_set_union_offline_rank_batch(n, intervals, queries)

You are given a fixed universe of n elements numbered 0 through n-1.
Each interval in `intervals` is a half-open range [l, r), meaning it contains elements l, l+1, ..., r-1.
The coverage of an element x is the number of intervals that contain x.

Each query in `queries` is a triple (l, r, k), where 0 <= l <= r <= n and 0 <= k <= len(intervals).
The query asks: how many elements x in [l, r) have coverage at least k?

Return a list of integers, one for each query, in the same order.

Rules:
- Intervals and query ranges are half-open: [l, r).
- Empty intervals and empty query ranges are allowed.
- If k = 0, every element in the query range counts.
- If k is larger than the maximum possible coverage, the answer is 0.
- Return only the list of integers.

Input size limits:
- n <= 200000
- len(intervals) <= 150000
- len(queries) <= 150000
- 0 <= l <= r <= n
- 0 <= k <= len(intervals)
- The solution must handle the largest inputs in about one second.

Worked example:
n = 6
intervals = [(0, 4), (2, 6)]
queries = [(0, 6, 1), (0, 6, 2), (0, 2, 1), (4, 6, 2)]

Coverage by element:
0: 1, 1: 1, 2: 2, 3: 2, 4: 1, 5: 1

Answers:
(0, 6, 1) -> 6
(0, 6, 2) -> 2
(0, 2, 1) -> 2
(4, 6, 2) -> 0

Return [6, 2, 2, 0].
'''

ENTRY = "online_set_union_offline_rank_batch"

def brute(n, intervals, queries):
    cov = [0] * n
    for l, r in intervals:
        for x in range(l, r):
            cov[x] += 1
    ans = []
    for l, r, k in queries:
        cnt = 0
        for x in range(l, r):
            if cov[x] >= k:
                cnt += 1
        ans.append(cnt)
    return ans

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [(0, 1, 0)]),
        (1, [(0, 1)], [(0, 1, 1)]),
        (2, [(0, 2)], [(0, 2, 1)]),
        (2, [(0, 1), (1, 2)], [(0, 2, 1), (0, 2, 2)]),
        (3, [(0, 3)], [(0, 3, 1)]),
        (3, [(0, 1), (1, 2), (2, 3)], [(0, 3, 1), (0, 3, 2)]),
        (4, [(0, 2), (1, 3), (2, 4)], [(0, 4, 1), (0, 4, 2), (0, 4, 3)]),
        (4, [(0, 4), (0, 4)], [(0, 4, 1), (0, 4, 2)]),
        (5, [(1, 4)], [(0, 5, 1), (1, 4, 1), (0, 1, 1)]),
        (5, [(1, 4)], [(0, 5, 0)]),
        (5, [(1, 4)], [(2, 2, 1)]),
        (6, [(0, 6), (0, 3), (3, 6)], [(0, 6, 2), (0, 6, 3)]),
        (6, [(0, 2), (2, 4), (4, 6)], [(0, 6, 1), (0, 6, 2)]),
        (7, [(0, 7)], [(0, 7, 1)]),
        (7, [], [(0, 7, 0)]),
        (8, [(0, 8), (0, 8), (0, 8)], [(0, 8, 3)]),
        (8, [(0, 4), (4, 8)], [(0, 8, 1), (0, 4, 1), (4, 8, 1)]),
        (9, [(2, 7)], [(0, 9, 1), (2, 7, 1), (0, 2, 1), (7, 9, 1)]),
        (10, [(0, 5), (5, 10)], [(0, 10, 1), (0, 5, 1), (5, 10, 1)]),
        (10, [(0, 10), (0, 5), (5, 10)], [(0, 10, 2), (0, 5, 2), (5, 10, 2), (0, 10, 3)]),
        (10, [(0, 10), (0, 5), (5, 10)], [(0, 10, 1), (0, 10, 2)]),
        (12, [(0, 12), (0, 12), (0, 12), (0, 12), (0, 12)], [(0, 12, 5)]),
        (12, [(0, 6), (6, 12), (0, 6), (6, 12)], [(0, 12, 2), (0, 6, 2), (6, 12, 2)]),
        (3, [(0, 3), (0, 3)], [(0, 3, 2)]),
        (4, [(0, 2), (2, 4), (0, 4)], [(0, 4, 2), (0, 4, 3)]),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        m = rng.randint(0, 3)
        intervals = []
        for _ in range(m):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            intervals.append((l, r))
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n)
            r = rng.randint(l, n)
            k = rng.randint(0, m)
            queries.append((l, r, k))
        cases.append((n, intervals, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 180000
        m = 140000
        intervals = []
        for _ in range(m):
            l = rng.randrange(n + 1)
            r = rng.randrange(l, n + 1)
            intervals.append((l, r))
        q = 140000
        queries = []
        for _ in range(q):
            l = rng.randrange(n + 1)
            r = rng.randrange(l, n + 1)
            k = rng.randrange(0, m + 1)
            queries.append((l, r, k))
        cases.append((n, intervals, queries))
    return cases
