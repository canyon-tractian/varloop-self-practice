SPEC = '''
convex_hull_lower_envelope_batch_query(segments, query_points)

segments: list of tuples (x1, y1, x2, y2). Each tuple describes a non-vertical straight line segment from (x1, y1) to (x2, y2). The segment covers x in [min(x1, x2), max(x1, x2)] and is the graph of the linear interpolation between the endpoints.

query_points: list of tuples (x, y). Only the x-coordinate of each query point is used; the y-coordinate is ignored.

Return a list with one entry per query point, in the same order. For query point (x, y), return the minimum y-value among all segments whose x-interval contains x. If no segment covers x, return None. If several segments attain the minimum, return that common value once.

Rules:
- Segments are non-vertical: x1 != x2.
- Coordinates are integers within [-10^9, 10^9].
- 0 <= len(segments) <= 50000 and 0 <= len(query_points) <= 50000.
- The solution must handle the largest sizes in about one second.
- Return values are floats or None.

Worked example:
segments = [(0, 0, 10, 10), (0, 10, 10, 0)]
query_points = [(5, 0), (0, 0), (10, 0), (20, 0)]
returns [5.0, 0.0, 0.0, None]
'''

ENTRY = "convex_hull_lower_envelope_batch_query"

def brute(segments, query_points):
    result = []
    for point in query_points:
        x = point[0]
        best = None
        for seg in segments:
            x1, y1, x2, y2 = seg
            lo = min(x1, x2)
            hi = max(x1, x2)
            if lo <= x <= hi:
                y = y1 + (y2 - y1) * (x - x1) / (x2 - x1)
                if best is None or y < best:
                    best = y
        result.append(best)
    return result

def gen_small(rng):
    tuples = []
    tuples.append(([], []))
    tuples.append(([], [(0, 0), (5, 3)]))
    tuples.append(([(0, 0, 10, 10)], [(5, 0), (-1, 0), (11, 0), (0, 0), (10, 10)]))
    tuples.append(([(0, 0, 10, 10), (0, 10, 10, 0)], [(5, 0), (0, 0), (10, 0)]))
    tuples.append(([(0, 5, 10, 5), (0, 5, 10, 5)], [(3, 0)]))
    tuples.append(([(-10, -5, 10, 5)], [(0, 0), (-10, 0), (10, 0), (-11, 0)]))
    tuples.append(([(0, 100, 100, 0), (0, 0, 100, 100)], [(50, 0)]))
    tuples.append(([(0, 0, 4, 8), (2, 0, 6, 8)], [(3, 0), (5, 0), (1, 0), (7, 0)]))
    tuples.append(([(0, 0, 10, 0), (0, -5, 10, -5)], [(5, 0)]))
    tuples.append(([(0, 0, 10, 10), (0, 10, 10, 10)], [(5, 0)]))
    tuples.append(([(-1000000, -1000000, 1000000, 1000000)], [(0, 0), (-1000000, 0), (1000000, 0)]))
    tuples.append(([(-100, -100, -50, -50), (50, 50, 100, 100)], [(-75, 0), (75, 0), (0, 0)]))
    for _ in range(15):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        segs = []
        for _ in range(n):
            x1 = rng.randint(-5, 5)
            x2 = x1 + rng.randint(1, 5)
            y1 = rng.randint(-10, 10)
            y2 = rng.randint(-10, 10)
            segs.append((x1, y1, x2, y2))
        pts = [(rng.randint(-7, 12), rng.randint(-10, 10)) for _ in range(m)]
        tuples.append((segs, pts))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 50000
        m = 50000
        segs = []
        for _ in range(n):
            x1 = rng.randint(0, 1000)
            x2 = x1 + rng.randint(1, 50)
            y1 = rng.randint(-1000, 1000)
            y2 = y1 + rng.randint(-50, 50)
            segs.append((x1, y1, x2, y2))
        pts = [(rng.randint(0, 1100), rng.randint(-1000, 1000)) for _ in range(m)]
        tuples.append((segs, pts))
    return tuples
