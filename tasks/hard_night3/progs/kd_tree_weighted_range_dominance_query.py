import random

SPEC = '''
kd_tree_weighted_range_dominance_query(points, queries)

You are given a 2D point set and many 2D dominance queries.

- `points` is a list of `[x, y, w]`, where `x` and `y` are integers and `w` is an integer weight.
- `queries` is a list of `[X, Y]`, where `X` and `Y` are integers.
- For each query `[X, Y]`, return the sum of the weights of all points `[px, py, pw]` such that `px <= X` and `py <= Y`.
- Return a list of integers, one answer per query, in the same order as `queries`.

Rules:
- Coordinates may be negative and may be as large as 10^9 in absolute value.
- Weights may be negative.
- Points may have duplicate coordinates, and queries may repeat.
- Ties are allowed and are included in the dominance test.
- The solution must work for `0 <= len(points) <= 20000` and `0 <= len(queries) <= 20000`, with coordinates and weights in `[-10^9, 10^9]`, and must finish the largest inputs in about one second.

Worked example:
points = [[1, 2, 10], [2, 1, 5], [3, 3, 7], [2, 2, 4]]
queries = [[2, 2], [1, 3], [3, 3]]
returns [19, 10, 26]
'''

ENTRY = "kd_tree_weighted_range_dominance_query"


def brute(points, queries):
    answers = []
    for query in queries:
        X, Y = query
        total = 0
        for point in points:
            px, py, pw = point
            if px <= X and py <= Y:
                total += pw
        answers.append(total)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([], [[0, 0]]),
        ([[0, 0, 5]], []),
        ([[0, 0, 5]], [[0, 0]]),
        ([[0, 0, 5]], [[-1, -1]]),
        ([[1, 2, 10], [2, 1, 5], [3, 3, 7], [2, 2, 4]], [[2, 2], [1, 3], [3, 3]]),
        ([[1, 1, 1], [1, 1, 2], [1, 1, 3]], [[1, 1]]),
        ([[-10**9, -10**9, 1], [10**9, 10**9, 2]], [[-10**9, -10**9], [10**9, 10**9]]),
        ([[0, 0, -5], [1, 1, 10]], [[0, 0], [1, 1]]),
        ([[5, 5, 7]], [[4, 100], [100, 4], [5, 5]]),
        ([[2, 2, 3], [2, 2, 4], [2, 2, 5]], [[2, 2], [1, 2], [2, 1]]),
        ([[-3, 4, 8], [4, -3, 9]], [[0, 0], [4, 4], [-3, -3]]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        m = rng.randint(0, 6)
        points = [[rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(-5, 5)] for _ in range(n)]
        queries = [[rng.randint(-4, 4), rng.randint(-4, 4)] for _ in range(m)]
        cases.append((points, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        points = [
            [rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9), rng.randint(-1000, 1000)]
            for _ in range(20000)
        ]
        queries = [
            [rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)]
            for _ in range(20000)
        ]
        cases.append((points, queries))
    return cases
