SPEC = '''
geometry_minimum_enclosing_triangle(points)

Given a list of planar points, compute the minimum positive area of a triangle whose three vertices are distinct points from the list.

Signature:
    geometry_minimum_enclosing_triangle(points)

Input:
    points: a list of [x, y] coordinate pairs.
    Each coordinate is an integer with -10**9 <= x, y <= 10**9.
    0 <= len(points) <= 2000.
    Duplicate points are allowed.
    Vertices are chosen by distinct index, not by unique coordinate value.
    Triangles with area 0 are ignored.

Output:
    If at least three points exist and at least one non-collinear triple exists, return the minimum positive triangle area as a float.
    Otherwise return None.
    If several triangles have the same minimum area, only the area is returned, so no tie-breaking is needed.

Rules:
    Use only points from the input list.
    Do not add new points.
    The area is computed from the three chosen points.
    The solution must handle the largest input sizes in about a second.

Worked example:
    geometry_minimum_enclosing_triangle([[0, 0], [4, 0], [0, 3], [10, 10]])
    returns 6.0
'''

ENTRY = "geometry_minimum_enclosing_triangle"


def brute(points):
    best = None
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            for k in range(j + 1, n):
                x3, y3 = points[k]
                area = abs((x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)) / 2
                if area > 0 and (best is None or area < best):
                    best = area
    return best


def gen_small(rng):
    fixed = [
        ([],),
        ([[5, 7]],),
        ([[1, 2], [3, 4]],),
        ([[0, 0], [1, 1], [2, 2]],),
        ([[0, 0], [4, 0], [0, 3]],),
        ([[1, 1], [1, 1], [2, 2]],),
        ([[3, 4], [3, 4], [3, 4]],),
        ([[-10**9, 10**9], [10**9, -10**9], [0, 0]],),
        ([[0, 0], [2, 0], [0, 2], [2, 2]],),
        ([[0, 0], [1, 0], [0, 1], [1, 1], [2, 0]],),
        ([[0, 0], [2, 0], [1, 1]],),
        ([[0, 0], [3, 0], [1, 2], [2, 2]],),
        ([[0, 0], [4, 0], [2, 2], [4, 4]],),
        ([[0, 0], [1, 1], [2, 0], [3, 1]],),
        ([[0, 0], [5, 0], [1, 1], [2, 1], [3, 1], [4, 1]],),
        ([[0, 0], [10, 0], [5, 5]],),
        ([[0, 0], [1, 2], [2, 1]],),
        ([[0, 0], [2, 2], [4, 0]],),
    ]
    random_sets = []
    for _ in range(10):
        n = rng.randint(3, 7)
        pts = [[rng.randint(-4, 4), rng.randint(-4, 4)] for _ in range(n)]
        random_sets.append((pts,))
    return fixed + random_sets


def gen_large(rng):
    large = []
    for _ in range(3):
        pts = [[rng.randint(-1000, 1000), rng.randint(-1000, 1000)] for _ in range(1997)]
        pts.extend([[0, 0], [1000, 0], [0, 1000]])
        large.append((pts,))
    return large
