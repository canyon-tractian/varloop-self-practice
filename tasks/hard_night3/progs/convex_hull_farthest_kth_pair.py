import math

SPEC = """
convex_hull_farthest_kth_pair(points, k, theta_deg)

points: list of n distinct nonzero 2D points, each a tuple (x, y) of int/float.
k: positive integer.
theta_deg: float in [0, 360].

For every unordered pair i < j, compute the smaller angle between the vectors
from the origin to points[i] and points[j], in degrees, in [0, 180].
The pair is feasible iff that angle is at most theta_deg.
Compute the Euclidean distance between the two points.
Return the kth largest feasible distance pair as a tuple (distance, i, j),
where i < j. Ties in distance are broken by smaller i, then smaller j.
If fewer than k feasible pairs exist, return None.

Limits: n up to 15000, k up to 10000. A good solution must finish all
large inputs in about one second. Brute force is not required to be fast.

Worked example:
points = [(1.0, 0.0), (0.0, 1.0), (2.0, 0.0)], k = 1, theta_deg = 90.0
Feasible pairs include (0, 1) distance sqrt(2), (0, 2) distance 1,
and (1, 2) distance sqrt(5). The largest is (sqrt(5), 1, 2).
"""

ENTRY = "convex_hull_farthest_kth_pair"


def brute(points, k, theta_deg):
    n = len(points)
    feasible = []
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            a1 = math.atan2(y1, x1)
            a2 = math.atan2(y2, x2)
            diff = abs(a1 - a2)
            if diff > math.pi:
                diff = 2.0 * math.pi - diff
            angle_deg = math.degrees(diff)
            if angle_deg <= theta_deg + 1e-9:
                dist = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
                feasible.append((dist, i, j))
    if len(feasible) < k:
        return None
    feasible.sort(key=lambda item: (-item[0], item[1], item[2]))
    dist, i, j = feasible[k - 1]
    return (dist, i, j)


def gen_small(rng):
    return [
        ([], 1, 90.0),
        ([(1.0, 0.0)], 1, 90.0),
        ([(1.0, 0.0), (2.0, 0.0)], 1, 0.0),
        ([(1.0, 0.0), (2.0, 0.0)], 1, 10.0),
        ([(1.0, 0.0), (0.0, 1.0)], 1, 90.0),
        ([(1.0, 0.0), (0.0, 1.0)], 1, 89.999),
        ([(1.0, 0.0), (0.0, 1.0)], 2, 90.0),
        ([(1.0, 0.0), (2.0, 0.0), (3.0, 0.0)], 2, 10.0),
        ([(1.0, 0.0), (2.0, 0.0), (3.0, 0.0)], 3, 10.0),
        ([(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0)], 1, 180.0),
        ([(1.0, 0.0), (-1.0, 0.0), (0.0, 1.0)], 1, 89.999),
        ([(1.0, 0.0), (2.0, 0.0), (0.0, 1.0)], 1, 0.0),
        ([(1.0, 0.0), (2.0, 0.0), (3.0, 0.0), (4.0, 0.0)], 4, 5.0),
        ([(1.0, 0.0), (2.0, 0.0), (3.0, 0.0), (4.0, 0.0)], 6, 5.0),
        ([(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)], 1, 90.0),
        ([(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)], 5, 90.0),
        ([(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)], 4, 90.0),
        ([(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0)], 5, 180.0),
        ([(1.0, 1.0), (2.0, 2.0), (0.0, 1.0)], 1, 45.0),
        ([(1.0, 1.0), (2.0, 2.0), (0.0, 1.0)], 1, 44.999),
        ([(1.0, 0.0), (1.0, 1.0), (0.0, 1.0)], 2, 90.0),
        ([(1.0, 0.0), (1.0, 1.0), (0.0, 1.0)], 3, 90.0),
        ([(2.0, 0.0), (1.0, 1.0), (0.0, 2.0)], 1, 90.0),
        ([(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0), (1.0, 1.0)], 2, 90.0),
        ([(1.0, 0.0), (0.0, 1.0), (-1.0, 0.0), (0.0, -1.0), (1.0, 1.0)], 20, 90.0),
        ([(3.0, 0.0), (0.0, 4.0)], 1, 90.0),
        ([(3.0, 0.0), (0.0, 4.0)], 1, 89.0),
        ([(1.0, 0.0), (0.0, 1.0), (0.0, -1.0)], 1, 180.0),
        ([(1.0, 0.0), (-1.0, 0.0)], 1, 180.0),
        ([(1.0, 0.0), (-1.0, 0.0)], 1, 179.0),
    ]


def gen_large(rng):
    n = 15000
    theta = 30.0
    pts = [
        (
            math.cos(math.radians(theta * i / (n - 1))),
            math.sin(math.radians(theta * i / (n - 1))),
        )
        for i in range(n)
    ]
    return [
        (pts, 1, theta),
        (pts, 5000, theta),
        (pts, 10000, theta),
    ]
