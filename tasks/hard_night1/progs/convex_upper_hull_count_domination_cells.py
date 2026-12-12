import random
from fractions import Fraction

SPEC = '''convex_upper_hull_count_domination_cells(lines, rect) -> int

lines is a list of [x1, y1, x2, y2], where each entry represents the infinite line through (x1, y1) and (x2, y2). All coordinates are integers and x1 < x2. rect is [x0, y0, x1, y1], with integer bounds and x0 < x1 and y0 < y1.

The query rectangle contains (x1 - x0) * (y1 - y0) unit lattice cells whose lower-left integer corners are (i, j), with i in [x0, x1 - 1] and j in [y0, y1 - 1]. Exclude the four corner cells whose lower-left corners are (x0, y0), (x1 - 1, y0), (x0, y1 - 1), and (x1 - 1, y1 - 1). If the rectangle is smaller than 2 by 2, a cell may be a corner cell once.

For a cell, use its center (i + 1/2, j + 1/2). The upper hull at x is max over all lines of y_line(x), where y_line(x) = y1 + (y2 - y1) * (x - x1) / (x2 - x1). A cell lies below the upper hull when its center y is <= the upper hull value at its center x. Return the number of non-corner cells satisfying this condition. If lines is empty, return 0.

Input limits: 0 <= len(lines) <= 4000; rect width and height are at most 2500; all coordinates are within [-10000, 10000]; x1 < x2 for every line. A solution must handle the largest sizes in about a second.

Worked example: lines = [[0, 0, 10, 10]], rect = [0, 0, 3, 3]. The upper hull is y = x. The non-corner cells are lower-left (1, 0), (0, 1), (1, 1), (2, 1), and (1, 2), with centers (1.5, 0.5), (0.5, 1.5), (1.5, 1.5), (2.5, 1.5), and (1.5, 2.5). Three of them satisfy center_y <= center_x, so the function returns 3.'''

ENTRY = "convex_upper_hull_count_domination_cells"


def brute(lines, rect):
    x0, y0, x1, y1 = rect
    if not lines:
        return 0

    parsed = []
    for line in lines:
        xa, ya, xb, yb = line
        parsed.append((Fraction(xa), Fraction(ya), Fraction(xb), Fraction(yb)))

    def y_at(line, x):
        xa, ya, xb, yb = line
        return ya + (yb - ya) * (x - xa) / (xb - xa)

    def upper_hull(x):
        return max(y_at(line, x) for line in parsed)

    count = 0
    for i in range(x0, x1):
        for j in range(y0, y1):
            if (i == x0 or i == x1 - 1) and (j == y0 or j == y1 - 1):
                continue
            cx = Fraction(i + 1, 2)
            cy = Fraction(j + 1, 2)
            if cy <= upper_hull(cx):
                count += 1
    return count


def gen_small(rng):
    tuples = [
        ([], [0, 0, 2, 2]),
        ([[0, 0, 1, 1]], [0, 0, 1, 1]),
        ([[0, 0, 1, 1]], [0, 0, 2, 2]),
        ([[0, 0, 10, 0], [0, 5, 10, 5]], [0, 0, 3, 3]),
        ([[0, 0, 2, 2], [0, 2, 2, 0]], [0, 0, 2, 2]),
        ([[0, 0, 4, 0], [0, 0, 4, 4]], [0, 0, 4, 4]),
        ([[-2, -1, 3, 2]], [-1, -1, 2, 2]),
        ([[0, 0, 1, -1], [0, 1, 1, 0]], [0, 0, 2, 2]),
        ([[0, 0, 3, 3], [0, 3, 3, 0], [0, 1, 3, 1]], [0, 0, 3, 3]),
        ([[0, 0, 5, 5]], [0, 0, 5, 5]),
        ([[0, 0, 2, 1], [0, 1, 2, 0]], [0, 0, 2, 2]),
        ([[0, 0, 1, 0], [0, 0, 1, 0]], [0, 0, 2, 2]),
        ([[0, 0, 4, 4], [0, 4, 4, 4]], [0, 0, 4, 4]),
        ([[0, 0, 2, 2]], [0, 0, 1, 5]),
        ([[0, 0, 5, 0]], [0, 0, 5, 1]),
        ([[0, 0, 2, 2], [0, 2, 2, 2]], [0, 0, 2, 2]),
        ([[-10000, -10000, 10000, 10000]], [-1, -1, 2, 2]),
        ([[-10000, 10000, 10000, -10000]], [-2, -2, 3, 3]),
        ([[0, 0, 3, 0], [0, 0, 3, 3], [0, 3, 3, 0]], [0, 0, 3, 3]),
        ([[0, 1, 2, 1], [0, 0, 2, 2]], [0, 0, 2, 2]),
    ]

    for _ in range(12):
        n = rng.randint(0, 3)
        lines = []
        for _ in range(n):
            xa = rng.randint(-2, 2)
            xb = xa + rng.randint(1, 3)
            ya = rng.randint(-3, 3)
            yb = rng.randint(-3, 3)
            lines.append([xa, ya, xb, yb])
        w = rng.randint(1, 4)
        h = rng.randint(1, 4)
        x0 = rng.randint(-1, 1)
        y0 = rng.randint(-1, 1)
        tuples.append((lines, [x0, y0, x0 + w, y0 + h]))

    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        lines = []
        for _ in range(4000):
            m = rng.randint(-3, 3)
            b = rng.randint(-50, 50)
            lines.append([0, b, 1, b + m])
        tuples.append((lines, [0, 0, 2500, 2500]))
    return tuples
