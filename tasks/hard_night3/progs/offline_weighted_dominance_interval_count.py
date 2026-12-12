SPEC = '''offline_weighted_dominance_interval_count(intervals, queries)

You are given many intervals and many query intervals.

- intervals is a list of triples (l, r, w), where 0 <= l <= r and w is a positive integer weight.
- queries is a list of pairs (L, R), where 0 <= L <= R.
- An interval (l, r, w) dominates a query (L, R) when l <= L and r >= R.
- For each query, return the sum of the weights of all intervals that dominate it.

Return a list of integers, one per query, in the same order as queries. If no interval dominates a query, return 0 for that query.

Input limits: 0 <= len(intervals), len(queries) <= 30000. Coordinates are integers up to 10^9. Weights are positive integers up to 10^9. The solution must handle the largest inputs in about one second.

Worked example:
intervals = [(1, 10, 5), (2, 8, 3), (3, 9, 4), (5, 6, 7)]
queries = [(4, 7), (1, 10), (2, 9)]
returns [12, 5, 5]
'''

ENTRY = "offline_weighted_dominance_interval_count"

def brute(intervals, queries):
    answers = []
    for L, R in queries:
        total = 0
        for l, r, w in intervals:
            if l <= L and r >= R:
                total += w
        answers.append(total)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [(1, 2)]),
        ([(1, 2, 5)], []),
        ([(1, 2, 5)], [(1, 2)]),
        ([(1, 2, 5)], [(2, 1)] if False else [(1, 3)]),
        ([(0, 10**9, 1)], [(0, 10**9)]),
        ([(0, 10**9, 1)], [(5, 5)]),
        ([(2, 8, 3), (2, 8, 4)], [(2, 8)]),
        ([(1, 10, 5), (1, 10, 7), (1, 10, 9)], [(1, 10)]),
        ([(1, 10, 5), (2, 9, 3), (3, 8, 4)], [(2, 9)]),
        ([(1, 10, 5), (2, 9, 3), (3, 8, 4)], [(1, 10)]),
        ([(5, 5, 10)], [(5, 5)]),
        ([(5, 5, 10)], [(4, 6)]),
        ([(1, 3, 2), (2, 4, 3), (3, 5, 4)], [(2, 4), (1, 5), (3, 3)]),
        ([(1, 4, 1), (2, 3, 2), (3, 4, 3)], [(2, 3), (1, 4), (2, 4)]),
    ]
    for _ in range(35):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 6)
            r = rng.randint(l, 6)
            w = rng.randint(1, 9)
            intervals.append((l, r, w))
        queries = []
        for _ in range(m):
            L = rng.randint(0, 6)
            R = rng.randint(L, 6)
            queries.append((L, R))
        cases.append((intervals, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        m = 30000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10**9)
            r = rng.randint(l, 10**9)
            w = rng.randint(1, 10**9)
            intervals.append((l, r, w))
        queries = []
        for _ in range(m):
            L = rng.randint(0, 10**9)
            R = rng.randint(L, 10**9)
            queries.append((L, R))
        cases.append((intervals, queries))
    return cases
