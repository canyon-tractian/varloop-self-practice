SPEC = '''
incremental_convex_hull_insertion_query(points, queries)

You are given 2D integer points arriving in order in `points`. Maintain the convex hull of all points seen so far. A point is a hull vertex only if it is an extreme corner of the hull; collinear boundary points and duplicate points are not separate vertices.

For each insertion, report whether the ordered list of hull vertices changes. The hull vertices are listed counterclockwise, starting from the lexicographically smallest vertex (smallest x, then smallest y).

After all insertions, answer `queries`: for each integer `k`, return the `k`th hull vertex (1-based) in that counterclockwise order. If `k` is not a positive integer within the hull size, return `None`.

Return a tuple `(changed, answers)`:
- `changed`: list of `bool`, length `len(points)`, where entry `i` is `True` iff inserting `points[i]` changes the ordered hull-vertex list.
- `answers`: list of length `len(queries)`, where each entry is a `[x, y]` list for a valid `k`, otherwise `None`.

Rules:
- Coordinates are integers in `[-1000000000, 1000000000]`.
- `len(points) <= 120000`, `len(queries) <= 60000`.
- Duplicate points are allowed.
- The solution must handle the largest inputs in about one second.

Worked example:
points = [[0, 0], [4, 0], [4, 4], [0, 4], [2, 2], [5, 5]]
queries = [1, 2, 3, 4, 5, 6]
returns ([True, True, True, True, False, True], [[0, 0], [4, 0], [5, 5], [0, 4], None, None])
'''

ENTRY = "incremental_convex_hull_insertion_query"

def brute(points, queries):
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    def hull(points):
        pts = sorted({tuple(p) for p in points})
        if len(pts) <= 1:
            return [list(p) for p in pts]
        lower = []
        for p in pts:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)
        upper = []
        for p in reversed(pts):
            while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)
        return [list(p) for p in lower[:-1] + upper[:-1]]

    pts = []
    changed = []
    for p in points:
        before = hull(pts)
        pts.append(p)
        after = hull(pts)
        changed.append(after != before)

    final = hull(pts)
    answers = []
    for k in queries:
        if not isinstance(k, int) or isinstance(k, bool):
            answers.append(None)
            continue
        if k < 1 or k > len(final):
            answers.append(None)
        else:
            answers.append(final[k - 1])
    return (changed, answers)

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [1, 2, 0, -1]),
        ([[3, 4]], [1, 2]),
        ([[0, 0], [0, 0]], [1, 2]),
        ([[0, 0], [1, 1], [2, 2]], [1, 2, 3]),
        ([[0, 0], [2, 0], [1, 1]], [1, 2, 3, 4]),
        ([[0, 0], [4, 0], [4, 4], [0, 4], [2, 2]], [1, 2, 3, 4, 5]),
        ([[0, 0], [10, 0], [10, 10], [0, 10], [5, 5], [5, 0]], [1, 2, 3, 4, 5, 6]),
        ([[-5, -5], [5, -5], [5, 5], [-5, 5]], [1, 2, 3, 4]),
        ([[0, 0], [1, 0], [1, 1], [0, 1], [2, 2]], [1, 2, 3, 4, 5]),
    ]
    for _ in range(22):
        n = rng.randint(0, 7)
        points = [[rng.randint(-3, 3), rng.randint(-3, 3)] for _ in range(n)]
        q = rng.randint(0, 5)
        queries = [rng.randint(-1, 6) for _ in range(q)]
        tuples.append((points, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 120000
        q = 60000
        points = [[rng.randint(0, 10000), rng.randint(0, 10000)] for _ in range(n)]
        queries = [rng.randint(1, 1000) for _ in range(q)]
        tuples.append((points, queries))
    return tuples
