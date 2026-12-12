SPEC = '''
cdq_offline_range_dominance_count(points, queries)

You are given n points and q offline queries.

Arguments:
- points: a list of n lists [x, y], where x and y are integers.
- queries: a list of q lists [l, r, X, Y], where 0 <= l <= r < n and X, Y are integers.

For each query [l, r, X, Y], count how many points i with l <= i <= r satisfy:
- points[i].x <= X
- points[i].y <= Y

Return a list of q integers, in the same order as queries.

Rules:
- Indices are 0-based and inclusive.
- Duplicate points and ties are allowed.
- Coordinates are integers from -1000000000 to 1000000000.
- 0 <= n <= 20000 and 0 <= q <= 20000.
- The solution must handle the largest sizes in about a second.

Worked example:
points = [[2, 3], [1, 4], [3, 1], [2, 2]]
queries = [[0, 3, 2, 3], [0, 1, 2, 3], [2, 3, 2, 2]]
returns [2, 1, 1]
'''

ENTRY = "cdq_offline_range_dominance_count"

def brute(points, queries):
    result = []
    for query in queries:
        l, r, X, Y = query
        count = 0
        for i in range(l, r + 1):
            x, y = points[i]
            if x <= X and y <= Y:
                count += 1
        result.append(count)
    return result

def gen_small(rng):
    return [
        ([], []),
        ([[5, 5]], []),
        ([[5, 5]], [[0, 0, 5, 5]]),
        ([[5, 5]], [[0, 0, 4, 5]]),
        ([[5, 5]], [[0, 0, 5, 4]]),
        ([[5, 5]], [[0, 0, 6, 6]]),
        ([[1, 10], [2, 20], [3, 30]], [[0, 2, 2, 20]]),
        ([[1, 10], [2, 20], [3, 30]], [[0, 2, 1, 10]]),
        ([[1, 10], [2, 20], [3, 30]], [[1, 2, 3, 30]]),
        ([[1, 10], [2, 20], [3, 30]], [[0, 0, 3, 30]]),
        ([[1, 10], [2, 20], [3, 30]], [[0, 2, 0, 0]]),
        ([[-5, -5], [5, 5]], [[0, 1, 0, 0]]),
        ([[-5, -5], [5, 5]], [[0, 1, -10, -10]]),
        ([[-5, -5], [5, 5]], [[0, 1, -5, -5]]),
        ([[0, 0], [0, 0], [0, 0]], [[0, 2, 0, 0]]),
        ([[0, 0], [0, 0], [0, 0]], [[0, 2, -1, -1]]),
        ([[10, 1], [1, 10], [5, 5]], [[0, 2, 5, 5]]),
        ([[10, 1], [1, 10], [5, 5]], [[0, 2, 10, 10]]),
        ([[10, 1], [1, 10], [5, 5]], [[1, 2, 5, 5]]),
        ([[10, 1], [1, 10], [5, 5]], [[0, 1, 5, 5]]),
        ([[1000000000, 1000000000], [-1000000000, -1000000000]], [[0, 1, 1000000000, 1000000000]]),
        ([[1000000000, 1000000000], [-1000000000, -1000000000]], [[0, 1, -1000000000, -1000000000]]),
        ([[7, 8]], [[0, 0, 7, 8], [0, 0, 6, 8], [0, 0, 7, 7], [0, 0, 8, 8]]),
        ([[1, 2], [3, 4], [5, 6], [7, 8]], [[0, 3, 4, 5], [1, 2, 4, 5], [0, 1, 4, 5], [2, 3, 4, 5]]),
        ([[2, 2], [1, 1], [3, 3]], [[0, 2, 2, 2]]),
        ([[2, 2], [1, 1], [3, 3]], [[0, 2, 1, 1]]),
        ([[2, 2], [1, 1], [3, 3]], [[1, 1, 2, 2]]),
        ([[2, 2], [1, 1], [3, 3]], [[0, 0, 1, 1]]),
        ([[5, 1], [4, 2], [3, 3], [2, 4], [1, 5]], [[0, 4, 3, 3]]),
        ([[5, 1], [4, 2], [3, 3], [2, 4], [1, 5]], [[0, 4, 5, 5]]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        q = 20000
        points = [
            [rng.randint(-1000000000, 1000000000), rng.randint(-1000000000, 1000000000)]
            for _ in range(n)
        ]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            X = rng.randint(-1000000000, 1000000000)
            Y = rng.randint(-1000000000, 1000000000)
            queries.append([l, r, X, Y])
        cases.append((points, queries))
    return cases
