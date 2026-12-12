import random

SPEC = '''
offline_dominance_count_on_intervals(points, queries)

points is a list of [x, y] integer pairs.
queries is a list of [l, r, t] integer triples, where l <= r.
For each query, count the number of points p = [px, py] such that
l <= px <= r and py >= t.
Return a list of integers, one count per query, in the same order as queries.

Input size limits:
- 0 <= len(points) <= 150000
- 0 <= len(queries) <= 150000
- all coordinates are integers from 0 to 1000000000
- l <= r for every query
- The solution must handle the largest sizes in about one second.

Example:
points = [[1, 10], [2, 20], [3, 30], [4, 5]]
queries = [[1, 3, 20], [2, 4, 10], [1, 4, 31]]
returns [2, 2, 0]
'''

ENTRY = "offline_dominance_count_on_intervals"


def brute(points, queries):
    answers = []
    for query in queries:
        l, r, t = query
        count = 0
        for p in points:
            px, py = p
            if l <= px <= r and py >= t:
                count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([], [[0, 10, 5]]),
        ([[5, 5]], [[0, 10, 5]]),
        ([[5, 5]], [[0, 10, 6]]),
        ([[5, 5]], [[6, 10, 5]]),
        ([[5, 5]], [[5, 5, 5]]),
        ([[1, 10], [2, 20], [3, 30]], [[1, 3, 20]]),
        ([[1, 5], [1, 5], [2, 5]], [[1, 2, 5]]),
        ([[1, 5], [2, 5], [3, 5]], [[1, 3, 5]]),
        ([[1, 1], [1, 2], [2, 1]], [[1, 1, 2]]),
        ([[0, 0], [1000000000, 1000000000]], [[0, 1000000000, 1000000000]]),
        ([[0, 1000000000], [1000000000, 0]], [[0, 1000000000, 1000000000]]),
        ([[7, 9]], [[0, 100, 1000000000]]),
        ([[3, 4], [3, 5], [4, 4], [4, 5]], [[3, 4, 5]]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        m = rng.randint(0, 5)
        points = [[rng.randint(0, 8), rng.randint(0, 8)] for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randint(0, 8)
            r = rng.randint(l, 8)
            t = rng.randint(0, 8)
            queries.append([l, r, t])
        cases.append((points, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        q = 120000
        points = [[rng.randint(1, 200000), rng.randint(1, 200000)] for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(1, 200000)
            r = rng.randint(l, 200000)
            t = rng.randint(1, 200000)
            queries.append([l, r, t])
        cases.append((points, queries))
    return cases
