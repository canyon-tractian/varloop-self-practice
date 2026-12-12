import random
import math

SPEC = '''
convex_region_max_xor_distance(points, region, min_angle_deg)

points: list of [x, y] integer pairs, guaranteed to lie inside region.
region: dict with keys "min" and "max", each a [x, y] list. The region is the closed square [min[0], max[0]] x [min[1], max[1]].
min_angle_deg: float in [0, 90].

For two points p and q, let a = p - region["min"] and b = q - region["min"].
The angle between p and q is the angle between a and b, computed in degrees from
atan2(abs(a.x * b.y - a.y * b.x), a.x * b.x + a.y * b.y).
If a or b is the zero vector, the angle is 0.

The xor distance between p and q is (p.x xor q.x) + (p.y xor q.y), using Python integer xor on nonnegative coordinates.

Choose two distinct points p and q whose angle is at least min_angle_deg and maximize their xor distance.
Return the maximum xor distance as an int, or -1 if no such pair exists.

Limits: |points| up to 20000; coordinates up to 1000000; min_angle_deg in [0, 90].
A solution must handle the largest inputs in about one second.

Worked example:
points = [[1, 2], [3, 1], [4, 4]]
region = {"min": [0, 0], "max": [10, 10]}
min_angle_deg = 45
returns 5
because only ([1, 2], [3, 1]) has angle at least 45 degrees, and its xor distance is (1 xor 3) + (2 xor 1) = 2 + 3 = 5.
'''

ENTRY = "convex_region_max_xor_distance"


def _angle_deg(a, b):
    ax, ay = a
    bx, by = b
    if ax == 0 and ay == 0:
        return 0.0
    if bx == 0 and by == 0:
        return 0.0
    cross = ax * by - ay * bx
    dot = ax * bx + ay * by
    return math.degrees(math.atan2(abs(cross), dot))


def brute(points, region, min_angle_deg):
    pts = [(int(p[0]), int(p[1])) for p in points]
    origin = (int(region["min"][0]), int(region["min"][1]))
    best = -1
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            a = (pts[i][0] - origin[0], pts[i][1] - origin[1])
            b = (pts[j][0] - origin[0], pts[j][1] - origin[1])
            if _angle_deg(a, b) >= min_angle_deg:
                d = (pts[i][0] ^ pts[j][0]) + (pts[i][1] ^ pts[j][1])
                if d > best:
                    best = d
    return best


def gen_small(rng):
    region = {"min": [0, 0], "max": [5, 5]}
    cases = [
        ([], region, 45),
        ([[2, 3]], region, 45),
        ([[2, 3], [2, 3]], region, 0),
        ([[2, 3], [2, 3]], region, 1),
        ([[5, 0], [0, 5]], region, 90),
        ([[5, 0], [0, 5]], region, 91),
        ([[1, 2], [3, 1], [4, 4]], region, 45),
        ([[0, 0], [5, 5]], region, 0),
        ([[0, 0], [5, 5]], region, 1),
        ([[1, 1], [2, 2], [3, 3]], region, 0),
        ([[1, 0], [0, 1], [1, 1]], region, 45),
        ([[2, 0], [0, 2], [2, 2]], region, 45),
        ([[3, 1], [1, 3], [2, 2]], region, 30),
        ([[4, 1], [1, 4], [2, 2]], region, 60),
        ([[5, 5], [0, 0]], region, 0),
        ([[5, 5], [0, 0]], region, 90),
        ([[1, 4], [4, 1], [2, 3]], region, 45),
        ([[0, 5], [5, 0], [5, 5]], region, 45),
        ([[2, 2], [4, 4], [0, 0]], region, 0),
        ([[1, 3], [3, 1], [0, 5]], region, 60),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        pts = [[rng.randint(0, 5), rng.randint(0, 5)] for _ in range(n)]
        cases.append((pts, region, rng.choice([0, 30, 45, 60, 90])))
    return cases


def gen_large(rng):
    region = {"min": [0, 0], "max": [1000000, 1000000]}
    region2 = {"min": [0, 0], "max": [1048575, 1048575]}
    region3 = {"min": [0, 0], "max": [1000000, 1000000]}

    pts1 = [[rng.randint(0, 1000000), rng.randint(0, 1000000)] for _ in range(20000)]
    pts2 = [[rng.randint(0, 1048575), rng.randint(0, 1048575)] for _ in range(20000)]
    pts3 = [[rng.randint(0, 1000000), rng.randint(0, 1000000)] for _ in range(20000)]

    return [
        (pts1, region, 45),
        (pts2, region2, 60),
        (pts3, region3, 30),
    ]
