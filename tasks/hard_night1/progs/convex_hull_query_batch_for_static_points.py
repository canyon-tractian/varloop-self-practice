SPEC = '''
convex_hull_query_batch_for_static_points(points, queries)

You are given a static set of points in the plane and a batch of queries.

points:
- A list of n integer coordinate pairs [x, y].
- 0 <= n <= 60000.
- -10**9 <= x, y <= 10**9.
- Duplicate points are allowed.

queries:
- A list of m query objects.
- 0 <= m <= 60000.
- Each query is a list whose first element is a string.
- ["support", dx, dy]: choose a point maximizing x*dx + y*dy.
  - dx and dy are integers, not both zero.
  - -10**6 <= dx, dy <= 10**6.
  - If several points attain the maximum value, return the smallest point index among them.
  - If points is empty, return -1.
- ["count_in_box", x1, y1, x2, y2]: count points whose coordinates lie in the inclusive axis-aligned rectangle.
  - The rectangle is normalized before counting, so x1 > x2 and/or y1 > y2 are allowed.
  - -10**9 <= x1, x2, y1, y2 <= 10**9.
  - If points is empty, return 0.

Return value:
- A list of m results, in the same order as queries.
- support results are integers (point indices, or -1 for empty points).
- count_in_box results are nonnegative integers.

Rules:
- Do not modify points or queries.
- All arithmetic is exact integer arithmetic.
- The solution must handle the largest sizes in about a second.

Worked example:
points = [[1, 2], [2, 1], [0, 0]]
queries = [
    ["support", 1, 1],
    ["count_in_box", 0, 0, 1, 2],
    ["support", -1, -1]
]
Returns [0, 2, 2].
'''

ENTRY = "convex_hull_query_batch_for_static_points"

def brute(points, queries):
    results = []
    for query in queries:
        kind = query[0]
        if kind == "support":
            _, dx, dy = query
            best_value = None
            best_index = None
            for i, point in enumerate(points):
                x, y = point
                value = x * dx + y * dy
                if best_value is None or value > best_value or (value == best_value and i < best_index):
                    best_value = value
                    best_index = i
            results.append(-1 if best_index is None else best_index)
        elif kind == "count_in_box":
            _, x1, y1, x2, y2 = query
            if x1 > x2:
                x1, x2 = x2, x1
            if y1 > y2:
                y1, y2 = y2, y1
            count = 0
            for point in points:
                x, y = point
                if x1 <= x <= x2 and y1 <= y <= y2:
                    count += 1
            results.append(count)
        else:
            raise ValueError("unknown query kind")
    return results

def gen_small(rng):
    cases = [
        ([], []),
        ([], [["support", 1, 0], ["count_in_box", 0, 0, 1, 1]]),
        ([[0, 0]], [["support", 1, 0]]),
        ([[0, 0]], [["count_in_box", 0, 0, 0, 0]]),
        ([[1, 2], [2, 1], [0, 0]], [["support", 1, 1], ["count_in_box", 0, 0, 1, 2], ["support", -1, -1]]),
        ([[1, 2], [2, 1]], [["support", 1, 1]]),
        ([[1, 0], [1, 0]], [["support", 1, 0]]),
        ([[-10**9, -10**9], [10**9, 10**9]], [["support", 1, 1], ["count_in_box", -10**9, -10**9, 10**9, 10**9]]),
        ([[0, 0], [1, 1], [2, 2]], [["count_in_box", 0, 0, 1, 1]]),
        ([[5, 5]], [["count_in_box", 0, 0, 1, 1]]),
        ([[0, 0], [1, 0], [0, 1]], [["count_in_box", 1, 1, 0, 0]]),
        ([[3, 4]], [["support", 3, 4]]),
        ([[3, 4], [4, 3]], [["support", 1, 0]]),
        ([[0, 0], [0, 0], [0, 0]], [["support", 5, -7], ["count_in_box", -1, -1, 1, 1]]),
        ([[-2, 5], [7, -1], [3, 3]], [["support", 0, 1]]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        points = [[rng.randint(-3, 3), rng.randint(-3, 3)] for _ in range(n)]
        m = rng.randint(0, 5)
        queries = []
        for _ in range(m):
            if rng.random() < 0.5:
                dx = rng.randint(-3, 3)
                dy = rng.randint(-3, 3)
                while dx == 0 and dy == 0:
                    dy = 1
                queries.append(["support", dx, dy])
            else:
                queries.append([
                    "count_in_box",
                    rng.randint(-4, 4),
                    rng.randint(-4, 4),
                    rng.randint(-4, 4),
                    rng.randint(-4, 4),
                ])
        cases.append((points, queries))
    return cases

def gen_large(rng):
    n = 60000
    m = 60000

    points1 = [[rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)] for _ in range(n)]
    queries1 = []
    for _ in range(m):
        if rng.random() < 0.5:
            dx = rng.randint(-1000, 1000)
            dy = rng.randint(-1000, 1000)
            while dx == 0 and dy == 0:
                dy = 1
            queries1.append(["support", dx, dy])
        else:
            queries1.append([
                "count_in_box",
                rng.randint(-10**9, 10**9),
                rng.randint(-10**9, 10**9),
                rng.randint(-10**9, 10**9),
                rng.randint(-10**9, 10**9),
            ])

    points2 = [[rng.randint(-50, 50), rng.randint(-50, 50)] for _ in range(n)]
    queries2 = []
    for _ in range(m):
        if rng.random() < 0.5:
            dx = rng.randint(-100, 100)
            dy = rng.randint(-100, 100)
            while dx == 0 and dy == 0:
                dy = 1
            queries2.append(["support", dx, dy])
        else:
            queries2.append([
                "count_in_box",
                rng.randint(-60, 60),
                rng.randint(-60, 60),
                rng.randint(-60, 60),
                rng.randint(-60, 60),
            ])

    points3 = [[i, 2 * i] for i in range(n)]
    queries3 = []
    for _ in range(m):
        if rng.random() < 0.5:
            if rng.random() < 0.5:
                queries3.append(["support", 2, -1])
            else:
                dx = rng.randint(-100, 100)
                dy = rng.randint(-100, 100)
                while dx == 0 and dy == 0:
                    dy = 1
                queries3.append(["support", dx, dy])
        else:
            queries3.append([
                "count_in_box",
                rng.randint(-1000, 100000),
                rng.randint(-2000, 200000),
                rng.randint(-1000, 100000),
                rng.randint(-2000, 200000),
            ])

    return [(points1, queries1), (points2, queries2), (points3, queries3)]
