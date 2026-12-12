SPEC = '''
minimum_slope_polyline_cover_width(points, weights) -> int

You are given n points with strictly increasing x-coordinates and n nonnegative integer weights.
A cover is a nonempty increasing subsequence of point indices. Selected points are polyline vertices;
unselected points pay their weight. For three consecutive selected vertices i < j < k, add

    slope_change_cost(i, j, k) =
        abs((y_j - y_i) * (x_k - x_j) - (y_k - y_j) * (x_j - x_i))

The cost of a cover is the sum of weights of unselected points plus the sum of slope_change_cost
over all consecutive triples of selected vertices. Return the minimum possible cost.

Rules:
- Empty input returns 0. A single point returns 0.
- Points must have strictly increasing x. Coordinates are integers with |x|, |y| <= 10^6.
- Weights are integers with 0 <= w <= 10^9.
- n is at most 600. The solution must handle the largest sizes in about a second.
- Return an integer.

Worked example:
    points = [(0, 0), (1, 10), (2, 0)]
    weights = [1, 100, 1]
    minimum_slope_polyline_cover_width(points, weights) == 1
because selecting points 0 and 1 pays weight 1 for point 2, and selecting points 1 and 2 pays weight 1 for point 0.
'''

ENTRY = "minimum_slope_polyline_cover_width"

def brute(points, weights):
    n = len(points)
    if n <= 1:
        return 0
    best = None
    for size in range(1, n + 1):
        for idxs in itertools.combinations(range(n), size):
            selected = set(idxs)
            total = 0
            for k, w in enumerate(weights):
                if k not in selected:
                    total += w
            for a, b, c in zip(idxs, idxs[1:], idxs[2:]):
                x1, y1 = points[a]
                x2, y2 = points[b]
                x3, y3 = points[c]
                total += abs((y2 - y1) * (x3 - x2) - (y3 - y2) * (x2 - x1))
            if best is None or total < best:
                best = total
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([(0, 0)], [5]),
        ([(0, 0), (10, 10)], [1, 2]),
        ([(0, 0), (1, 1), (2, 2)], [10, 20, 30]),
        ([(0, 0), (1, 10), (2, 0)], [1, 100, 1]),
        ([(0, 0), (5, 5), (10, 10), (15, 15)], [1, 2, 3, 4]),
        ([(0, 0), (1, 0), (2, 0), (3, 0)], [100, 1, 1, 1]),
        ([(0, 0), (1, 1), (2, 3), (3, 6)], [1, 1, 1, 1]),
        ([(0, 0), (2, 1), (4, 4), (6, 9)], [5, 5, 5, 5]),
        ([(0, 0), (1, 2), (2, 1), (3, 2)], [7, 7, 7, 7]),
        ([(0, 0), (10, 0), (20, 10), (30, 20)], [0, 0, 0, 0]),
        ([(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)], [1, 2, 3, 4, 5]),
        ([(0, 0), (1, 5), (2, 10), (3, 15), (4, 20)], [1, 1, 1, 1, 1]),
        ([(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)], [1, 2, 3, 4, 5, 6]),
        ([(0, 0), (1, 2), (2, 4), (3, 6), (4, 8), (5, 10)], [6, 5, 4, 3, 2, 1]),
        ([(0, 0), (1, 1), (2, 0), (3, 1), (4, 0), (5, 1)], [1, 1, 1, 1, 1, 1]),
        ([(0, 0), (1, 3), (2, 1), (3, 2), (4, 4), (5, 3), (6, 5)], [1, 1, 1, 1, 1, 1, 1]),
        ([(0, 0), (100, 100), (200, 0), (300, 100)], [9, 9, 9, 9]),
        ([(0, 0), (1, -5), (2, -10), (3, -15)], [1, 2, 3, 4]),
        ([(0, 0), (1, 0), (2, -1), (3, -2)], [1, 2, 3, 4]),
        ([(0, 0), (1, 1), (2, 1), (3, 1), (4, 1)], [5, 5, 5, 5, 5]),
        ([(0, 0), (1, 2), (2, 2), (3, 2), (4, 2)], [5, 5, 5, 5, 5]),
        ([(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)], [1, 1, 1, 1, 1, 1, 1]),
        ([(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7)], [1, 1, 1, 1, 1, 1, 1, 1]),
        ([(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8)], [1, 1, 1, 1, 1, 1, 1, 1, 1]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        pts = []
        ws = []
        x = 0
        for _ in range(n):
            x += rng.randint(1, 3)
            pts.append((x, rng.randint(-3, 5)))
            ws.append(rng.randint(0, 10))
        cases.append((pts, ws))
    return cases

def gen_large(rng):
    cases = []
    for kind in range(3):
        n = 600
        pts = []
        ws = []
        for i in range(n):
            if kind == 0:
                pts.append((i * 10, 3 * i))
            elif kind == 1:
                pts.append((i * 7 + 3, (i * i) % 101 - 50))
            else:
                pts.append((i * 5 + 1, (i * 37 + 11) % 103 - 51))
            ws.append(rng.randint(0, 10 ** 9))
        cases.append((pts, ws))
    return cases
