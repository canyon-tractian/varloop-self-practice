SPEC = '''
weighted_difference_array_interval_queries(intervals, queries)

You are given value-weighted intervals and query regions.

`intervals` is a list of tuples `(left, right, priority, weight, color)`.
`queries` is a list of tuples `(left, right, color, min_weight)`.

All coordinates are integers. An interval covers every integer point `x` with `left <= x <= right`. A query region `[ql, qr]` covers every integer point `x` with `ql <= x <= qr`.

For each query, consider only intervals `i` such that:
1. `i` intersects the query region, i.e. `i.left <= qr` and `i.right >= ql`;
2. `i.color == query.color`;
3. `i.weight >= query.min_weight`.

Return a list of length `len(queries)`, in query order. For each query return the minimum `priority` among the qualifying intervals, or `-1` if there are no qualifying intervals. Ties in priority do not matter because only the priority value is returned.

Constraints:
- `0 <= len(intervals) <= 100000`
- `0 <= len(queries) <= 100000`
- `0 <= left <= right <= 1000000000` for intervals and queries
- `1 <= priority <= 1000000000`
- `1 <= weight <= 1000000000`
- `0 <= color <= 999`
- `0 <= min_weight <= 1000000000`
- The largest inputs must be handled in about one second.

Worked example:
intervals = [
    (1, 10, 5, 3, 2),
    (2, 8, 4, 10, 2),
    (0, 20, 9, 5, 1),
    (5, 15, 7, 2, 2),
]
queries = [
    (3, 7, 2, 5),
    (6, 9, 2, 8),
    (0, 1, 1, 0),
    (20, 30, 2, 1),
]
returns [4, 4, 9, -1].
'''

ENTRY = "weighted_difference_array_interval_queries"


def brute(intervals, queries):
    answers = []
    for query in queries:
        ql, qr, qcolor, min_weight = query
        best = None
        for interval in intervals:
            l, r, priority, weight, color = interval
            if color != qcolor:
                continue
            if weight < min_weight:
                continue
            if l <= qr and r >= ql:
                if best is None or priority < best:
                    best = priority
        answers.append(-1 if best is None else best)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 10, 1, 0)]),
        ([(0, 10, 5, 1, 0)], []),
        ([(5, 5, 7, 3, 9)], [(5, 5, 9, 3)]),
        ([(5, 5, 7, 3, 9)], [(6, 6, 9, 3)]),
        ([(1, 10, 5, 10, 1), (1, 10, 5, 10, 1)], [(2, 3, 1, 1)]),
        ([(1, 10, 5, 10, 1), (1, 10, 3, 10, 1)], [(2, 3, 1, 1)]),
        ([(1, 10, 5, 10, 1), (1, 10, 3, 1, 1)], [(2, 3, 1, 5)]),
        ([(1, 10, 5, 10, 1), (1, 10, 3, 10, 2)], [(2, 3, 1, 1)]),
        ([(1, 10, 5, 10, 1), (1, 10, 3, 10, 1)], [(2, 3, 1, 11)]),
        ([(1, 10, 5, 10, 1)], [(2, 3, 1, 10)]),
        ([(1, 10, 5, 10, 1)], [(2, 3, 1, 11)]),
        ([(1, 10, 5, 10, 1)], [(11, 20, 1, 1)]),
        ([(1, 10, 5, 10, 1)], [(10, 20, 1, 1)]),
        ([(1, 10, 5, 10, 1)], [(0, 1, 1, 1)]),
        ([(1, 10, 5, 10, 1)], [(1, 10, 1, 1)]),
        ([(1, 10, 5, 10, 1)], [(2, 9, 1, 1)]),
        ([(1, 10, 5, 10, 1)], [(1, 1, 1, 1)]),
        ([(1, 10, 5, 10, 1)], [(10, 10, 1, 1)]),
        ([(1, 10, 5, 10, 1), (2, 9, 3, 10, 1), (3, 8, 4, 10, 1)], [(4, 7, 1, 1)]),
        ([(1, 10, 5, 10, 1), (2, 9, 3, 10, 1), (3, 8, 4, 10, 1)], [(1, 1, 1, 1)]),
        ([(1, 10, 5, 10, 1), (2, 9, 3, 10, 1), (3, 8, 4, 10, 1)], [(10, 10, 1, 1)]),
        ([(1, 10, 5, 10, 1), (2, 9, 3, 10, 1), (3, 8, 4, 10, 1)], [(2, 9, 1, 1)]),
        ([(1, 10, 5, 10, 1), (2, 9, 3, 10, 1), (3, 8, 4, 10, 1)], [(3, 8, 1, 1)]),
        ([(1, 10, 5, 10, 1), (2, 9, 3, 10, 1), (3, 8, 4, 10, 1)], [(4, 7, 2, 1)]),
        ([(1, 10, 5, 10, 1), (2, 9, 3, 10, 1), (3, 8, 4, 10, 1)], [(5, 6, 1, 11)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 5)
            intervals.append((l, r, rng.randint(1, 20), rng.randint(1, 20), rng.randint(0, 2)))
        queries = []
        for _ in range(m):
            l = rng.randint(0, 15)
            r = l + rng.randint(0, 5)
            queries.append((l, r, rng.randint(0, 2), rng.randint(0, 20)))
        cases.append((intervals, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(100000):
            l = rng.randint(0, 999000000)
            r = l + rng.randint(0, 1000000)
            intervals.append((l, r, rng.randint(1, 1000000000), rng.randint(1, 1000000000), rng.randint(0, 999)))
        queries = []
        for _ in range(100000):
            l = rng.randint(0, 999000000)
            r = l + rng.randint(0, 1000000)
            queries.append((l, r, rng.randint(0, 999), rng.randint(0, 1000000000)))
        cases.append((intervals, queries))
    return cases
