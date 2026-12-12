```python
SPEC = '''
convex_hull_quantized_boundary_area_count(points, r)

Task:
- `points` is a list of integer pairs `(x, y)`.
- `r` is a nonnegative integer.
- The convex grid shell of radius `r` is the set `S_r` of lattice points on the boundary of the square `[-r, r] x [-r, r]`:
  - `(i, r)` and `(i, -r)` for `-r <= i <= r`,
  - `(r, j)` and `(-r, j)` for `-r <= j <= r`.
- For each input point `p`, find `q(p)` in `S_r` minimizing squared Euclidean distance `(p[0]-q[0])**2 + (p[1]-q[1])**2`.
- If several points in `S_r` are equally near, choose the one with smaller `x`, then smaller `y`.
- Let `R` be the set of all `q(p)` for `p in points`.
- Compute the convex hull of `R`.
- Return twice the area of that hull as an integer. If `R` has fewer than 3 points, return `0`.

Input limits:
- `0 <= len(points) <= 20000`
- `0 <= r <= 100000`
- `-10**9 <= x, y <= 10**9`
- The solution must handle the largest inputs in about one second.

Worked example:
`points = [(5, 0), (-5, 0), (0, 5), (0, -5), (10, 10)]`, `r = 2`
returns `16`.
'''

ENTRY = "convex_hull_quantized_boundary_area_count"

def brute(points, r):
    S = []
    if r == 0:
        S.append((0, 0))
    else:
        for i in range(-r, r + 1):
            S.append((i, r))
            S.append((i, -r))
        for j in range(-r + 1, r):
            S.append((r, j))
            S.append((-r, j))

    qs = []
    for p in points:
        best = None
        best_key = None
        for q in S:
            d = (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
            key = (d, q[0], q[1])
            if best_key is None or key < best_key:
                best_key = key
                best = q
        qs.append(best)

    pts = sorted(set(qs))
    if len(pts) <= 1:
        return 0

    lower = []
    for p in pts:
        while len(lower) >= 2:
            o = lower[-2]
            a = lower[-1]
            cross = (a[0] - o[0]) * (p[1] - o[1]) - (a[1] - o[1]) * (p[0] - o[0])
            if cross <= 0:
                lower.pop()
            else:
                break
        lower.append(p)

    upper = []
    for p in reversed(pts):
        while len(upper) >= 2:
            o = upper[-2]
            a = upper[-1]
            cross = (a[0] - o[0]) * (p[1] - o[1]) - (a[1] - o[1]) * (p[0] - o[0])
            if cross <= 0:
                upper.pop()
            else:
                break
        upper.append(p)

    hull = lower[:-1] + upper[:-1]
    if len(hull) < 3:
        return 0

    s = 0
    for i in range(len(hull)):
        x1, y1 = hull[i]
        x2, y2 = hull[(i + 1) % len(hull)]
        s += x1 * y2 - x2 * y1
    return abs(s)

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 3),
        ([(0, 0)], 0),
        ([(0, 0)], 2),
        ([(5, 5)], 2),
        ([(5, 5), (5, 5)], 2),
        ([(1, 1), (2, 2), (3, 3)], 1),
        ([(0, 0), (1, 0), (0, 1)], 0),
        ([(-3, -3), (3, 3)], 2),
        ([(2, 2), (-2, -2), (2, -2), (-2, 2)], 2),
        ([(10, 0), (-10, 0), (0, 10), (0, -10)], 3),
        ([(0, 5), (5, 0), (0, -5), (-5, 0)], 1),
        ([(4, 4), (-4, -4), (4, -4), (-4, 4)], 2),
        ([(0, 0), (0, 1), (1, 0), (1, 1)], 1),
        ([(2, 0), (0, 2), (-2, 0), (0, -2)], 2),
        ([(1, 2), (2, 1), (-1, 2), (-2, 1)], 2),
        ([(0, 0), (0, 0), (0, 0)], 5),
        ([(100, 100)], 10),
        ([(100, -100), (-100, 100)], 5),
        ([(0, 7), (7, 0), (0, -7), (-7, 0)], 3),
        ([(3, 3), (-3, 3), (3, -3), (-3, -3)], 2),
        ([(0, 0), (0, 2), (2, 0)], 2),
        ([(5, 5), (-5, -5), (5, -5), (-5, 5)], 4),
        ([(2, 1), (1, 2), (-2, 1), (-1, 2)], 2),
        ([(0, 0), (1, 1), (2, 2), (3, 3)], 1),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        pts = [(rng.randint(-4, 4), rng.randint(-4, 4)) for _ in range(n)]
        cases.append((pts, rng.randint(0, 3)))
    return cases

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 20000
        pts = [(rng