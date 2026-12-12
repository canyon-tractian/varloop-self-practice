SPEC = '''
line_segment_stabbing_count_batch(segments, points)

segments is a list of (x1, y1, x2, y2) integer tuples. Each segment has distinct endpoints.
points is a list of (x, y) integer tuples.

Return a list of integers of the same length as points. For each point, count how many
segments intersect that point. Intersection means the point lies on the segment,
including endpoints. Duplicate segments and duplicate points are counted separately.

Rules:
- Coordinates are integers in [-10**9, 10**9].
- 0 <= len(segments) <= 10000 and 0 <= len(points) <= 10000.
- The solution must handle the largest inputs in about one second.
- Do not mutate the inputs.
- Return only the list of counts.

Worked example:
segments = [(0, 0, 10, 0), (5, -5, 5, 5), (0, 0, 10, 10)]
points = [(5, 0), (0, 0), (3, 3), (7, 7)]
return [2, 2, 1, 1]
'''

ENTRY = "line_segment_stabbing_count_batch"

def brute(segments, points):
    def on_segment(p, s):
        x, y = p
        x1, y1, x2, y2 = s
        cross = (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)
        if cross != 0:
            return False
        return min(x1, x2) <= x <= max(x1, x2) and min(y1, y2) <= y <= max(y1, y2)

    return [sum(1 for s in segments if on_segment(p, s)) for p in points]

def gen_small(rng):
    return [
        ([], []),
        ([], [(0, 0)]),
        ([(0, 0, 1, 1)], []),
        ([(0, 0, 1, 1)], [(0, 0)]),
        ([(0, 0, 10, 0)], [(5, 0)]),
        ([(0, 0, 10, 0)], [(5, 1)]),
        ([(0, 0, 10, 0)], [(10, 0)]),
        ([(0, 0, 10, 0)], [(-1, 0)]),
        ([(0, 0, 10, 0)], [(11, 0)]),
        ([(0, 0, 10, 10)], [(5, 5)]),
        ([(0, 0, 10, 10)], [(5, 4)]),
        ([(0, 0, 10, 10)], [(0, 10)]),
        ([(0, 0, 10, 0), (5, -5, 5, 5)], [(5, 0)]),
        ([(0, 0, 10, 0), (5, -5, 5, 5)], [(5, 5)]),
        ([(0, 0, 10, 0), (5, -5, 5, 5)], [(5, -5)]),
        ([(0, 0, 10, 0), (5, -5, 5, 5)], [(0, 0)]),
        ([(0, 0, 10, 0), (5, -5, 5, 5)], [(10, 0)]),
        ([(0, 0, 10, 0), (0, 0, 10, 0)], [(5, 0)]),
        ([(0, 0, 10, 0)], [(5, 0), (5, 0)]),
        ([(0, 0, 10, 0)], [(5, 0), (6, 0), (7, 0)]),
        ([(-100, -100, 100, 100)], [(0, 0)]),
        ([(-100, -100, 100, 100)], [(50, 50)]),
        ([(-100, -100, 100, 100)], [(50, -50)]),
        ([(0, 0, 0, 10)], [(0, 5)]),
        ([(0, 0, 10, 0)], [(0, 0), (10, 0)]),
        ([(2, 3, 4, 7)], [(3, 5)]),
        ([(2, 3, 4, 7)], [(3, 4)]),
        ([(0, 0, 10, 0), (0, 0, 10, 0), (0, 0, 10, 0)], [(5, 0)]),
        ([(0, 0, 1, 0)], [(0, 0), (1, 0), (2, 0)]),
        ([(10**9, -10**9, -10**9, 10**9)], [(0, 0)]),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        segments = []
        for _ in range(10000):
            while True:
                x1 = rng.randint(-1000, 1000)
                y1 = rng.randint(-1000, 1000)
                x2 = rng.randint(-1000, 1000)
                y2 = rng.randint(-1000, 1000)
                if (x1, y1) != (x2, y2):
                    break
            segments.append((x1, y1, x2, y2))
        points = [(rng.randint(-1000, 1000), rng.randint(-1000, 1000)) for _ in range(10000)]
        out.append((segments, points))
    return out
