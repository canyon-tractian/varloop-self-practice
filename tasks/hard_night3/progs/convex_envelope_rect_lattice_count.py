import random

SPEC = '''
convex_envelope_rect_lattice_count(lines, rects)

A lattice cell is identified by its integer lower-left corner (x, y).
`lines` is a nonempty list of [m, c] pairs defining lines y = m*x + c.
The upper envelope at integer x is U(x) = max(m*x + c for [m, c] in lines).
`rects` is a list of [x1, y1, x2, y2] with x1 <= x2 and y1 <= y2.

For each rectangle, count integer lattice cells (x, y) such that:
1. x1 <= x <= x2 and y1 <= y <= y2;
2. y <= U(x);
3. (x, y) is not one of the four corner cells of the rectangle, namely
   (x1, y1), (x2, y1), (x1, y2), and (x2, y2).
   If the rectangle has zero width or zero height, the corner set has fewer than four points.

Return a list of integers, one per rectangle, in the same order as `rects`.

Input limits: 1 <= len(lines) <= 2000, 1 <= len(rects) <= 2000.
Coordinates are integers from -2_000_000_000 to 2_000_000_000.
Slopes are integers from -1000 to 1000 and intercepts are integers from -1_000_000 to 1_000_000.
The solution must handle the largest sizes in about one second.

Worked example:
lines = [[1, 0], [-1, 4]]
rects = [[0, 0, 4, 4]]
U(x) = max(x, -x + 4).
Counting integer points in [0, 4] x [0, 4] with y <= U(x), excluding the four corners, gives 17.
Return [17].
'''

ENTRY = "convex_envelope_rect_lattice_count"

def brute(lines, rects):
    answers = []
    for rect in rects:
        x1, y1, x2, y2 = rect
        corners = {(x1, y1), (x2, y1), (x1, y2), (x2, y2)}
        total = 0
        for x in range(x1, x2 + 1):
            upper = max(m * x + c for m, c in lines)
            y_hi = min(y2, upper)
            y_lo = y1
            for y in range(y_lo, y_hi + 1):
                if (x, y) in corners:
                    continue
                total += 1
        answers.append(total)
    return answers

def gen_small(rng):
    cases = [
        ([[1, 0]], [[0, 0, 0, 0]]),
        ([[1, 0]], [[0, 0, 2, 2]]),
        ([[1, 0], [1, 0]], [[0, 0, 1, 1]]),
        ([[-1, 2], [1, 2]], [[0, 0, 2, 2]]),
        ([[2, -3]], [[0, 0, 3, 3]]),
        ([[0, 5]], [[-1, 0, 1, 10]]),
        ([[1, -100]], [[0, 0, 5, 10]]),
        ([[1, 100]], [[0, 0, 5, 10]]),
        ([[1, 0], [-1, 0]], [[0, 0, 4, 4]]),
        ([[3, 1], [-2, 5]], [[-2, -2, 2, 2]]),
        ([[1, 0]], [[2, 2, 2, 5]]),
        ([[1, 0]], [[0, 3, 4, 3]]),
        ([[1, 0], [2, 0]], [[0, 0, 10, 10]]),
        ([[-1, 0], [-2, 0]], [[-5, -5, 0, 5]]),
        ([[5, -10]], [[0, 0, 10, 10]]),
        ([[1, 1], [-1, 1]], [[-3, -1, 3, 3]]),
        ([[0, 0]], [[0, 0, 3, 3]]),
        ([[1, -1], [1, 1]], [[0, 0, 5, 5]]),
        ([[2, 0], [-2, 0]], [[-2, 0, 2, 4]]),
        ([[1, 2], [-1, 2], [0, 3]], [[-2, 0, 2, 4]]),
        ([[1, 0]], [[0, 0, 0, 5]]),
        ([[1, 0]], [[0, 0, 5, 0]]),
        ([[-1, 1], [1, 1]], [[0, 0, 2, 2]]),
        ([[1, 0], [-1, 2]], [[0, 0, 3, 3]]),
        ([[2, 1], [-3, 4]], [[-1, -1, 3, 3]]),
        ([[1, 0]], [[0, 0, 1, 1]]),
        ([[-2, 3], [2, 3], [0, 4]], [[-2, 0, 2, 5]]),
        ([[4, -8], [-1, 2]], [[-3, -2, 4, 3]]),
        ([[1, 1], [2, -1], [-1, 0]], [[-2, -2, 2, 2]]),
        ([[0, -5]], [[0, 0, 4, 4]]),
    ]
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        lines = [
            [rng.randint(-1000, 1000), rng.randint(-1_000_000, 1_000_000)]
            for _ in range(2000)
        ]
        rects = []
        for _ in range(2000):
            x1 = rng.randint(-1_000_000_000, 1_000_000_000)
            y1 = rng.randint(-1_000_000_000, 1_000_000_000)
            x2 = x1 + rng.randint(0, 1_000_000_000)
            y2 = y1 + rng.randint(0, 1_000_000_000)
            rects.append([x1, y1, x2, y2])
        cases.append((lines, rects))
    return cases
