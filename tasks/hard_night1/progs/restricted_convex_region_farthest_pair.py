SPEC = '''
restricted_convex_region_farthest_pair(points, polygon, anchor, min_angle_deg)

You are given a set of integer 2D points that lie on or inside a restricted convex region. The region is described by polygon, a list of integer vertices in counterclockwise order. anchor is an integer 2D point inside or on the region. min_angle_deg is an integer between 0 and 180 inclusive.

For two points p_i and p_j, form the vectors u = p_i - anchor and v = p_j - anchor. The angle between u and v is measured in degrees using atan2(abs(u.x*v.y - u.y*v.x), u.x*v.x + u.y*v.y). If either vector is zero, the angle is defined as 0 degrees.

Choose a pair of distinct point indices i < j whose angle is at least min_angle_deg and whose squared Euclidean distance is maximized. If several pairs attain the maximum squared distance, choose the pair with the smallest i, and among those the smallest j.

Return a list [i, j, squared_distance]. If no valid pair exists, return [-1, -1, 0].

Input size limits: up to 6000 points, up to 128 polygon vertices, integer coordinates within [-1000000, 1000000]. The solution must handle the largest sizes in about a second.

Worked example:
points = [[3, 4], [-3, -4], [4, 3]]
polygon = [[-10, -10], [10, -10], [10, 10], [-10, 10]]
anchor = [0, 0]
min_angle_deg = 90
The valid pair (0, 1) has angle 180 and squared distance 100. The pair (1, 2) is valid but has squared distance 98. Therefore return [0, 1, 100].
'''

ENTRY = "restricted_convex_region_farthest_pair"


def brute(points, polygon, anchor, min_angle_deg):
    import math
    n = len(points)
    best_d2 = -1
    best_pair = None
    for i in range(n):
        pi = points[i]
        ux = pi[0] - anchor[0]
        uy = pi[1] - anchor[1]
        for j in range(i + 1, n):
            pj = points[j]
            vx = pj[0] - anchor[0]
            vy = pj[1] - anchor[1]
            if ux == 0 and uy == 0 or vx == 0 and vy == 0:
                angle = 0.0
            else:
                dot = ux * vx + uy * vy
                cross = ux * vy - uy * vx
                angle = math.degrees(math.atan2(abs(cross), dot))
            if angle >= min_angle_deg:
                d2 = (pi[0] - pj[0]) ** 2 + (pi[1] - pj[1]) ** 2
                if d2 > best_d2:
                    best_d2 = d2
                    best_pair = (i, j)
    if best_pair is None:
        return [-1, -1, 0]
    return [best_pair[0], best_pair[1], best_d2]


def gen_small(rng):
    square = [[-10, -10], [10, -10], [10, 10], [-10, 10]]
    return [
        ([], square, [0, 0], 0),
        ([[1, 2]], square, [0, 0], 0),
        ([[1, 2], [3, 4]], square, [0, 0], 0),
        ([[5, 5], [5, 5]], square, [0, 0], 0),
        ([[1, 0], [-1, 0]], square, [0, 0], 90),
        ([[1, 0], [1, 0]], square, [0, 0], 0),
        ([[0, 0], [3, 4]], square, [0, 0], 0),
        ([[0, 0], [3, 4]], square, [0, 0], 1),
        ([[3, 4], [4, 3]], square, [0, 0], 0),
        ([[3, 4], [-3, -4]], square, [0, 0], 180),
        ([[3, 4], [-3, -4]], square, [0, 0], 179),
        ([[1, 0], [0, 1]], square, [0, 0], 90),
        ([[1, 0], [0, 1]], square, [0, 0], 91),
        ([[2, 0], [0, 2]], square, [0, 0], 90),
        ([[10, 10], [-10, -10]], square, [0, 0], 180),
        ([[10, 10], [10, -10]], square, [0, 0], 90),
        ([[10, 10], [-10, 10]], square, [0, 0], 90),
        ([[10, 10], [-10, -10], [10, -10]], square, [0, 0], 90),
        ([[10, 0], [-10, 0], [0, 10], [0, -10]], square, [0, 0], 90),
        ([[10, 0], [-10, 0], [0, 10], [0, -10]], square, [0, 0], 91),
        ([[5, 0], [-5, 0], [0, 5], [0, -5]], square, [0, 0], 90),
        ([[6, 8], [8, 6], [-6, -8], [-8, -6]], square, [0, 0], 90),
        ([[3, 4], [4, 3], [-3, -4], [-4, -3]], square, [0, 0], 90),
        ([[1, 1], [-1, -1], [1, -1], [-1, 1]], square, [0, 0], 90),
        ([[2, 0], [0, 2], [-2, 0], [0, -2]], square, [0, 0], 90),
        ([[1, 2], [2, 1], [-1, -2], [-2, -1]], square, [0, 0], 90),
        ([[4, 0], [0, 3], [-4, 0], [0, -3]], square, [0, 0], 90),
        ([[7, 0], [0, 1], [-7, 0], [0, -1]], square, [0, 0], 90),
        ([[5, 5], [-5, 5], [-5, -5], [5, -5]], square, [0, 0], 90),
        ([[9, 1], [-9, -1], [1, 9], [-1, -9]], square, [0, 0], 90),
    ]


def gen_large(rng):
    square = [[-100, -100], [100, -100], [100, 100], [-100, 100]]
    out = []
    for min_angle in (60, 90, 120):
        points = [[rng.randint(-100, 100), rng.randint(-100, 100)] for _ in range(6000)]
        out.append((points, square, [0, 0], min_angle))
    return out
