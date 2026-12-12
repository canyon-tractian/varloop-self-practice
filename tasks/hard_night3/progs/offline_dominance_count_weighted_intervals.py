SPEC = '''
offline_dominance_count_weighted_intervals(intervals, queries)

Intervals and queries are lists of [left, right, weight] triples.
An interval dominates a query iff:
  interval.left <= query.left
  interval.right >= query.right
  interval.weight >= query.weight

Return a list of integers, one per query, giving how many intervals dominate that query.

Input limits:
  0 <= len(intervals), len(queries) <= 150000
  left <= right
  left, right, weight are integers in [0, 1000000000]
  The solution must handle the largest sizes in about one second.

Worked example:
  intervals = [[1, 10, 5], [2, 8, 10], [0, 20, 3]]
  queries   = [[3, 7, 4], [1, 10, 5], [5, 6, 6]]
  return [2, 1, 1]
'''

ENTRY = "offline_dominance_count_weighted_intervals"

def brute(intervals, queries):
    result = []
    for query in queries:
        ql, qr, qw = query
        count = 0
        for interval in intervals:
            l, r, w = interval
            if l <= ql and r >= qr and w >= qw:
                count += 1
        result.append(count)
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([], [[1, 2, 3]]),
        ([[1, 2, 3]], []),
        ([[5, 5, 7]], [[5, 5, 7]]),
        ([[1, 10, 5]], [[2, 8, 5]]),
        ([[1, 10, 5], [2, 8, 10], [0, 20, 3]], [[3, 7, 4], [1, 10, 5], [5, 6, 6]]),
        ([[0, 100, 0]], [[50, 60, 0]]),
        ([[0, 100, 0]], [[50, 60, 1]]),
        ([[10, 20, 100]], [[10, 20, 100]]),
        ([[10, 20, 100]], [[10, 20, 101]]),
        ([[1, 2, 1], [1, 2, 2], [1, 2, 3]], [[1, 2, 2]]),
        ([[1, 100, 1], [50, 60, 100]], [[40, 70, 50]]),
        ([[1, 10, 5], [1, 10, 5], [1, 10, 5]], [[1, 10, 5]]),
        ([[1, 10, 5], [1, 10, 4]], [[1, 10, 5]]),
        ([[1, 10, 5], [1, 9, 5]], [[1, 10, 5]]),
        ([[1, 10, 5], [2, 10, 5]], [[1, 10, 5]]),
        ([[1, 10, 5], [1, 10, 4]], [[1, 10, 4]]),
        ([[5, 5, 5], [5, 5, 6]], [[5, 5, 6]]),
        ([[1, 3, 1], [2, 4, 1], [3, 5, 1]], [[2, 4, 1]]),
        ([[1, 4, 1], [2, 3, 1]], [[2, 3, 1]]),
        ([[1, 4, 1], [2, 3, 2]], [[2, 3, 1]]),
        ([[1, 4, 2], [2, 3, 1]], [[2, 3, 1]]),
        ([[1, 4, 1], [2, 3, 1]], [[1, 4, 1]]),
        ([[1, 4, 1], [2, 3, 1]], [[2, 3, 2]]),
        ([[0, 0, 0]], [[0, 0, 0]]),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            w = rng.randint(0, 10)
            intervals.append([l, r, w])
        queries = []
        for _ in range(m):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            w = rng.randint(0, 10)
            queries.append([l, r, w])
        cases.append((intervals, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        m = 150000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 999000)
            r = l + rng.randint(0, 1000)
            w = rng.randint(0, 1000000000)
            intervals.append([l, r, w])
        queries = []
        for _ in range(m):
            l = rng.randint(0, 999000)
            r = l + rng.randint(0, 1000)
            w = rng.randint(0, 1000000000)
            queries.append([l, r, w])
        cases.append((intervals, queries))
    return cases
