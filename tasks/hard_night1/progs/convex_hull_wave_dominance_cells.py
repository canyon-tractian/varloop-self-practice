SPEC = '''
convex_hull_wave_dominance_cells(points, width, height)

points is a list of integer (x, y) pairs. width and height are integers with 1 <= width, height <= 1000. Each point satisfies 0 <= x < width and 0 <= y < height. The number of points is between 0 and 2000.

Let x_min and x_max be the minimum and maximum x coordinates among points. For an integer grid line x with 0 <= x <= width, define hull_height(x) as follows:
- If there are no points, or x < x_min or x > x_max, hull_height(x) = -infinity.
- Otherwise, hull_height(x) is the maximum y such that the point (x, y) lies in the convex hull of points. This is the upper boundary of the convex hull.
- Points with the same x are ordered by decreasing y; only the largest-y point at that x can affect hull_height. Points lying on a straight upper-hull edge do not create separate vertices.

A unit grid cell (i, j), where 0 <= i < width and 0 <= j < height, covers the square [i, i + 1] x [j, j + 1]. The cell is dominated if its top edge is at or below the hull over the whole cell, i.e. hull_height(i) >= j + 1 and hull_height(i + 1) >= j + 1. Because hull_height is concave, this is equivalent to j + 1 <= min(hull_height(i), hull_height(i + 1)).

Sweep cell columns from left to right. In each column, cells are considered from the bottom upward; the first floor(min(hull_height(i), hull_height(i + 1))) cells, namely j = 0, 1, ..., are dominated, capped by height. Return the total number of dominated cells as an integer.

Limits: the largest cases have width = height = 1000 and 1500 points. A correct solution must handle all three largest cases in about a second.

Worked example:
points = [(0, 1), (2, 1), (1, 3)]
width = 3
height = 4

hull_height(0) = 1, hull_height(1) = 3, hull_height(2) = 1, hull_height(3) = -infinity.
Column 0: min(hull_height(0), hull_height(1)) = 1, so floor(1) = 1 dominated cell, namely (0, 0).
Column 1: min(hull_height(1), hull_height(2)) = 1, so floor(1) = 1 dominated cell, namely (1, 0).
Column 2: hull_height(3) = -infinity, so 0 dominated cells.
Return 2.
'''

ENTRY = "convex_hull_wave_dominance_cells"


def brute(points, width, height):
    from fractions import Fraction

    pts = [(int(p[0]), int(p[1])) for p in points]
    if not pts:
        return 0

    x_min = min(p[0] for p in pts)
    x_max = max(p[0] for p in pts)
    NEG = Fraction(-10**18, 1)

    def hull_height(x):
        if x < x_min or x > x_max:
            return NEG
        best = NEG
        n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]
            for j in range(n):
                x2, y2 = pts[j]
                if x1 == x2:
                    if x1 == x:
                        value = Fraction(y1, 1)
                    else:
                        continue
                else:
                    lo = min(x1, x2)
                    hi = max(x1, x2)
                    if x < lo or x > hi:
                        continue
                    value = Fraction(y1, 1) + (
                        Fraction(y2, 1) - Fraction(y1, 1)
                    ) * Fraction(x - x1, x2 - x1)
                if value > best:
                    best = value
        return best

    total = 0
    for i in range(width):
        left = hull_height(i)
        right = hull_height(i + 1)
        if left == NEG or right == NEG:
            continue
        m = left if left < right else right
        kmax = m.numerator // m.denominator
        count = min(height, kmax)
        if count < 0:
            count = 0
        total += count
    return total


def gen_small(rng):
    cases = [
        ([], 1, 1),
        ([], 3, 4),
        ((1, 1), 2, 2),
        ((0, 0), 1, 1),
        ((0, 0), 3, 3),
        ((2, 2), 3, 3),
        ((0, 1), (2, 1), (1, 3), 3, 4),
        ((0, 1), (2, 1), (1, 3), 4, 5),
        ((1, 0), (1, 2), (1, 1), 3, 3),
        ((0, 1), (1, 1), (2, 1), 3, 3),
        ((0, 0), (1, 1), (2, 2), 3, 3),
        ((0, 2), (1, 1), (2, 0), 3, 3),
        ((0, 0), (2, 0), (1, 1), 3, 2),
        ((0, 0), (2, 0), (1, 2), 3, 3),
        ((0, 0), (1, 2), (2, 0), (1, 1), 3, 3),
        ((0, 0), (1, 0), (2, 0), (1, 2), 3, 3),
        ((0, 0), (2, 0), (0, 2), (2, 2), 3, 3),
        ((0, 0), (2, 2), (1, 0), 3, 3),
        ((0, 0), (2, 0), (1, 0), 3, 2),
        ((0, 0), (2, 0), (1, 1), (1, 2), 3, 3),
        ((0, 0), (1, 1), (2, 1), (2, 0), 3, 2),
        ((0, 0), (2, 0), (1, 1), (1, 0), 3, 2),
        ((0, 0), (1, 1), (2, 1), (2, 2), 3, 3),
        ((0, 0), (2, 0), (1, 2), (1, 1), 3, 3),
        ((0, 0), (0, 0), (2, 0), 3, 2),
        ((0, 0), (2, 0), (1, 2), (1, 1), (1, 0), 3, 3),
    ]

    for _ in range(12):
        w = rng.randint(1, 4)
        h = rng.randint(1, 4)
        n = rng.randint(0, 5)
        pts = [(rng.randint(0, w - 1), rng.randint(0, h - 1)) for _ in range(n)]
        cases.append((pts, w, h))

    return cases


def gen_large(rng):
    random_points = [(rng.randint(0, 999), rng.randint(0, 999)) for _ in range(1500)]
    structured_points = [(i % 1000, (i * 37) % 1000) for i in range(1500)]
    tied_x_points = [(i % 500, (i * 13) % 1000) for i in range(1500)]
    return [
        (random_points, 1000, 1000),
        (structured_points, 1000, 1000),
        (tied_x_points, 1000, 1000),
    ]
