import math

SPEC = '''
convex_cone_max_distance_query(points, cones)

points: list of integer [x, y] pairs.
cones: list of [apex, ray1, ray2], where apex is an integer [x, y],
ray1 and ray2 are nonzero float direction vectors. For every cone,
ray1 and ray2 are not collinear and the angle between them is strictly
less than 180 degrees. The interior of a cone is the set of points
apex + s*ray1 + t*ray2 with s >= 0 and t >= 0.

Return a list of floats, one value per cone, in the same order. Each
value is the greatest Euclidean distance between any two points of
points that lie inside that cone, rounded to 6 decimal places. If fewer
than two points lie inside a cone, return 0.0 for that cone.

Limits: 0 <= len(points) <= 5000, 0 <= len(cones) <= 100. Point
coordinates are integers in [-10^9, 10^9]. The largest inputs must be
handled in about one second.

Worked example:
points = [[0, 0], [4, 0], [0, 3], [-1, 1]]
cones = [[[0, 0], [1.0, 0.0], [0.0, 1.0]]]
The points inside the first-quadrant cone are [0, 0], [4, 0], and [0, 3].
The greatest distance is between [4, 0] and [0, 3], namely 5.0.
Return [5.0].
'''

ENTRY = "convex_cone_max_distance_query"

def brute(points, cones):
    def cross(ax, ay, bx, by):
        return ax * by - ay * bx

    def inside(point, apex, ray1, ray2):
        ax, ay = apex
        ux, uy = ray1
        vx, vy = ray2
        px, py = point
        dx, dy = px - ax, py - ay
        cross_uv = cross(ux, uy, vx, vy)
        if abs(cross_uv) < 1e-12:
            return False
        s = cross(dx, dy, vx, vy) / cross_uv
        t = cross(ux, uy, dx, dy) / cross_uv
        eps = 1e-9
        return s >= -eps and t >= -eps

    answers = []
    for cone in cones:
        apex, ray1, ray2 = cone
        chosen = [p for p in points if inside(p, apex, ray1, ray2)]
        best = 0.0
        for i in range(len(chosen)):
            x1, y1 = chosen[i]
            for j in range(i + 1, len(chosen)):
                x2, y2 = chosen[j]
                d = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
                if d > best:
                    best = d
        answers.append(round(best, 6))
    return answers

def gen_small(rng):
    first_quadrant = ([0, 0], [1.0, 0.0], [0.0, 1.0])
    cases = [
        ([], []),
        ([], [first_quadrant]),
        ([[1, 2]], [first_quadrant]),
        ([[1, 2], [4, 6]], [first_quadrant]),
        ([[0, 0], [4, 0], [0, 3], [-1, 1]], [first_quadrant]),
        ([[0, 0], [2, 0], [0, 2]], [first_quadrant]),
        ([[1, 1], [1, 1]], [first_quadrant]),
        ([[5, 5]], [first_quadrant]),
        ([[5, 5], [6, 6]], [first_quadrant]),
        ([[0, 0], [10, 0], [0, 10], [10, 10]], [first_quadrant]),
        ([[0, 0], [3, 0], [0, 4], [3, 4]], [first_quadrant]),
        ([[0, 0], [1, 0], [0, 1]], [([1, 1], [1.0, 0.0], [0.0, 1.0])]),
        ([[0, 0], [-1, 1], [1, -1]], [first_quadrant]),
        ([[2, 2], [2, 5], [5, 2]], [first_quadrant]),
        ([[0, 0], [7, 0], [0, 7], [7, 7]], [first_quadrant]),
        ([[3, 4], [4, 3], [0, 0]], [first_quadrant]),
        ([[0, 0], [5, 5]], [([0, 0], [1.0, 0.0], [-1.0, 1.0])]),
        ([[0, 0], [1, 1], [2, 2]], [([0, 0], [1.0, 1.0], [1.0, -1.0])]),
        ([[0, 0], [2, 0], [0, 2], [2, 2]], [([0, 0], [1.0, 0.0], [0.0, 1.0]), ([0, 0], [1.0, 1.0], [1.0, -1.0])]),
        ([[0, 0], [9, 0], [0, 9]], [([0, 0], [1.0, 0.0], [0.0, 1.0])]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        pts = [[rng.randint(-3, 3), rng.randint(-3, 3)] for _ in range(n)]
        m = rng.randint(0, 2)
        cones = []
        for _ in range(m):
            theta = rng.uniform(0.4, 2.6)
            apex = [rng.randint(-2, 2), rng.randint(-2, 2)]
            cones.append((apex, [1.0, 0.0], [math.cos(theta), math.sin(theta)]))
        cases.append((pts, cones))
    return cases[:25]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        m = 100
        pts = [[rng.randint(-1000, 1000), rng.randint(-1000, 1000)] for _ in range(n)]
        cones = []
        for _ in range(m):
            theta = rng.uniform(0.5, 2.5)
            apex = [rng.randint(-100, 100), rng.randint(-100, 100)]
            cones.append((apex, [1.0, 0.0], [math.cos(theta), math.sin(theta)]))
        cases.append((pts, cones))
    return cases
