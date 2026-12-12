import math

SPEC = '''
Task: minimum_circumference_convex_hull_excluded(points, forbidden_center, forbidden_radius, query_point, candidate_centers)

Choose one center from candidate_centers and a radius R. For a fixed center c, the smallest valid R is the maximum distance from c to any point in points (R = 0 when points is empty).

A candidate center c is feasible iff:
- every point p in points satisfies dist(c, p) <= R;
- the query point is strictly outside the disk: dist(c, query_point) > R;
- the disk does not intersect the forbidden circular region: dist(c, forbidden_center) >= R + forbidden_radius.

Return a tuple (radius, center), where center is the chosen candidate center as a list of two floats and radius is a float. If no candidate center is feasible, return None. Among feasible candidates, choose the smallest radius. Radii within 1e-9 are considered equal; ties are broken by the earlier candidate in candidate_centers.

Input limits: len(points) <= 20000, len(candidate_centers) <= 20000, all coordinates are in [-100000, 100000], and forbidden_radius is in [0, 100]. The largest cases must be solved in about a second.

Worked example:
points = [[0, 0], [4, 0]]
forbidden_center = [10, 10]
forbidden_radius = 1
query_point = [2, 5]
candidate_centers = [[2, 0], [0, 0]]

For center [2, 0], R = 2, dist(center, query_point) = 5 > 2, and dist(center, forbidden_center) = sqrt(164) >= 3, so it is feasible. For center [0, 0], R = 4, also feasible. The minimum radius is 2, so the function returns (2.0, [2.0, 0.0]).
'''

ENTRY = "minimum_circumference_convex_hull_excluded"

def brute(points, forbidden_center, forbidden_radius, query_point, candidate_centers):
    best = None  # (radius, index, center)
    for idx, c in enumerate(candidate_centers):
        cx = float(c[0])
        cy = float(c[1])
        r = 0.0
        for p in points:
            d = math.hypot(cx - float(p[0]), cy - float(p[1]))
            if d > r:
                r = d
        if math.hypot(cx - float(query_point[0]), cy - float(query_point[1])) <= r:
            continue
        if math.hypot(cx - float(forbidden_center[0]), cy - float(forbidden_center[1])) < r + float(forbidden_radius):
            continue
        if best is None or r < best[0] - 1e-9:
            best = (r, idx, [cx, cy])
        # equal-radius candidates keep the earlier index
    if best is None:
        return None
    return (best[0], best[2])

def gen_small(rng):
    cases = [
        ([], [10, 10], 1, [5, 5], [[0, 0]]),
        ([], [0, 0], 1, [5, 5], [[0, 0]]),
        ([], [10, 10], 1, [0, 0], [[0, 0]]),
        ([[3, 4]], [100, 100], 1, [50, 50], [[0, 0]]),
        ([[0, 0]], [100, 100], 1, [0, 0], [[0, 0]]),
        ([[0, 0], [4, 0]], [10, 10], 1, [2, 5], [[2, 0], [0, 0]]),
        ([[0, 0], [10, 0]], [100, 100], 1, [5, 10], [[5, 1], [5, -1]]),
        ([[0, 0], [10, 0]], [100, 100], 1, [5, 10], [[5, 1], [5, -1], [5, 0]]),
        ([[0, 0], [10, 0]], [5, 0], 1, [5, 10], [[5, 0], [20, 0]]),
        ([[0, 0], [10, 0]], [5, 0], 1, [5, 10], [[5, 10], [20, 0]]),
        ([[0, 0], [10, 0]], [5, 0], 1, [5, 10], [[0, 0], [10, 0], [5, 0]]),
        ([[0, 0], [10, 0]], [5, 0], 1, [5, 10], []),
        ([[0, 0]], [0, 0], 0, [1, 0], [[0, 0]]),
        ([[0, 0]], [0, 0], 2, [10, 0], [[0, 0]]),
        ([[0, 0], [10, 0]], [5, 0], 0, [5, 10], [[5, 0]]),
        ([[0, 0], [10, 0]], [5, 0], 0, [5, 10], [[5, 6]]),
        ([[0, 0], [10, 0]], [5, 0], 0, [5, 10], [[5, 20]]),
        ([[0, 0], [10, 0]], [100, 100], 1, [5, 10], [[5, 0]]),
        ([[-10000, -10000], [10000, 10000]], [50000, 50000], 100, [60000, 60000], [[0, 0]]),
        ([[10000, 10000]], [-10000, -10000], 100, [0, 0], [[10000, 10000]]),
        ([[0, 0], [10, 0]], [100, 100], 1, [5, 10], [[5, 1], [5, 1]]),
        ([[0, 0], [10, 0]], [100, 100], 1, [5, 10], [[5, 1], [5, -1], [5, 0], [0, 0]]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        points = [[rng.randint(-6, 6), rng.randint(-6, 6)] for _ in range(n)]
        candidates = [[rng.randint(-6, 6), rng.randint(-6, 6)] for _ in range(m)]
        forbidden_center = [rng.randint(-8, 8), rng.randint(-8, 8)]
        forbidden_radius = rng.choice([0, 1, 2])
        query_point = [rng.randint(-8, 8), rng.randint(-8, 8)]
        cases.append((points, forbidden_center, forbidden_radius, query_point, candidates))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        m = 20000
        points = [[rng.randint(-1000, 1000), rng.randint(-1000, 1000)] for _ in range(n)]
        candidates = [[rng.randint(-1000, 1000), rng.randint(-1000, 1000)] for _ in range(m)]
        forbidden_center = [50000, 50000]
        forbidden_radius = rng.choice([0, 1, 50])
        query_point = [60000, 60000]
        cases.append((points, forbidden_center, forbidden_radius, query_point, candidates))
    return cases
