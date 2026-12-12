import math

SPEC = '''
batch_optimal_angle_from_convex_hull_points(polygon, queries)

You are given a static strictly convex polygon given by its vertices in counterclockwise order, with no repeated first/last vertex and at least 3 vertices. You are also given a list of query points. For each query point q and each hull edge i (from polygon[i] to polygon[(i + 1) % n], where n is the number of vertices), compute the angle at q subtended by that edge:

    u = polygon[i] - q
    v = polygon[(i + 1) % n] - q
    angle(q, i) = atan2(abs(u.x * v.y - u.y * v.x), u.x * v.x + u.y * v.y)

This angle lies in [0, pi]. For each query q, find the edge index i that maximizes angle(q, i). If several edge indices give the same maximum angle, return the smallest such index.

Return a list of integers, one per query, in the same order as queries.

Rules:
- polygon is a list of [x, y] or (x, y) pairs, CCW, strictly convex, at least 3 vertices.
- queries is a list of [x, y] or (x, y) pairs.
- No query point equals a polygon vertex.
- Coordinates are finite floats with absolute value at most 1e6.
- 3 <= len(polygon) <= 20000 and 0 <= len(queries) <= 20000.
- The solution must handle the largest sizes in about a second.

Worked example:
batch_optimal_angle_from_convex_hull_points([(0, 0), (4, 0), (0, 3)], [(1, 1)]) == [1]
'''

ENTRY = "batch_optimal_angle_from_convex_hull_points"


def brute(polygon, queries):
    n = len(polygon)
    out = []
    for q in queries:
        best_i = 0
        best_angle = -1.0
        for i in range(n):
            p = polygon[i]
            r = polygon[(i + 1) % n]
            ux = p[0] - q[0]
            uy = p[1] - q[1]
            vx = r[0] - q[0]
            vy = r[1] - q[1]
            cross = ux * vy - uy * vx
            dot = ux * vx + uy * vy
            ang = math.atan2(abs(cross), dot)
            if ang > best_angle:
                best_angle = ang
                best_i = i
        out.append(best_i)
    return out


def gen_small(rng):
    cases = [
        ([(0, 0), (4, 0), (0, 3)], []),
        ([(0, 0), (4, 0), (0, 3)], [(1, 1)]),
        ([(0, 0), (4, 0), (0, 3)], [(100, 100)]),
        ([(1, -1), (1, 1), (-1, 1), (-1, -1)], [(0, 0)]),
        ([(1, -1), (1, 1), (-1, 1), (-1, -1)], [(2, 0)]),
        ([(1, -1), (1, 1), (-1, 1), (-1, -1)], [(0, 2), (-2, 0), (0, -2), (2, 0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [(0, 0)]),
        ([(2, 0), (-1, 2), (-1, -2)], [(0, 0)]),
    ]
    while len(cases) < 28:
        n = rng.choice([3, 4, 5, 6])
        theta = rng.uniform(0.0, 2.0 * math.pi)
        poly = [
            (math.cos(theta + 2.0 * math.pi * k / n),
             math.sin(theta + 2.0 * math.pi * k / n))
            for k in range(n)
        ]
        nq = rng.randint(1, 3)
        qs = []
        for _ in range(nq):
            radius = rng.uniform(2.0, 4.0)
            phi = rng.uniform(0.0, 2.0 * math.pi)
            qs.append((radius * math.cos(phi), radius * math.sin(phi)))
        cases.append((poly, qs))
    return cases


def gen_large(rng):
    cases = []
    for k in range(3):
        n = 20000
        m = 20000
        theta = 0.7 * k
        poly = [
            (math.cos(theta + 2.0 * math.pi * i / n),
             math.sin(theta + 2.0 * math.pi * i / n))
            for i in range(n)
        ]
        qs = [
            (2.0 * math.cos(2.0 * math.pi * j / m + 0.3 * k),
             2.0 * math.sin(2.0 * math.pi * j / m + 0.3 * k))
            for j in range(m)
        ]
        cases.append((poly, qs))
    return cases
