import itertools
from fractions import Fraction

SPEC = '''
fractional_stabbing_cover_with_xor_colors(points, intervals, demands)

points: list of [pos, color], where pos is an integer and color is an integer.
intervals: list of [left, right, weight], where left <= right and weight is a positive integer.
demands: dict mapping color -> nonnegative integer demand.

Each interval i may be assigned x_i in {0, 1/2, 1}. Interval i covers point p if
left_i <= pos_p <= right_p. The coverage of point p is sum_i x_i over intervals i covering p.
For every color c in demands, the sum of coverage(p) over all points p with color c must be at
least demands[c]. Minimize sum_i weight_i * x_i.

Return the minimum cost as a float. Return -1.0 if no assignment satisfies all demands.

Limits: up to 200 intervals, 500 points, 50 colors, demands up to 10^6, weights up to 10^6.
A correct solution must handle the largest cases in about a second.

Worked example:
points = [[0, 1], [10, 1], [5, 2]]
intervals = [[0, 5, 2], [5, 10, 3], [0, 10, 10]]
demands = {1: 2, 2: 1}
returns 5.0
'''

ENTRY = "fractional_stabbing_cover_with_xor_colors"

def brute(points, intervals, demands):
    n = len(intervals)
    values = (Fraction(0), Fraction(1, 2), Fraction(1))
    best = None
    for combo in itertools.product(values, repeat=n):
        covered = []
        for p in points:
            pos, color = p[0], p[1]
            s = Fraction(0)
            for i, iv in enumerate(intervals):
                l, r, w = iv
                if l <= pos <= r:
                    s += combo[i]
            covered.append((color, s))
        ok = True
        for c, d in demands.items():
            need = Fraction(d)
            s = sum((cov for color, cov in covered if color == c), Fraction(0))
            if s < need:
                ok = False
                break
        if not ok:
            continue
        cost = sum((Fraction(iv[2]) * combo[i] for i, iv in enumerate(intervals)), Fraction(0))
        if best is None or cost < best:
            best = cost
    if best is None:
        return -1.0
    return float(best)

def gen_small(rng):
    cases = [
        ([], [], {}),
        ([], [[0, 10, 5]], {}),
        ([[3, 1]], [[0, 5, 2]], {1: 1}),
        ([[3, 1]], [[4, 5, 2]], {1: 1}),
        ([[3, 1]], [[0, 5, 2]], {1: 0}),
        ([[0, 1], [10, 1]], [[0, 10, 7]], {1: 2}),
        ([[0, 1], [10, 1]], [[0, 5, 2], [5, 10, 3]], {1: 2}),
        ([[5, 2]], [[0, 10, 4]], {2: 1}),
        ([[0, 1], [10, 1], [5, 2]], [[0, 5, 2], [5, 10, 3], [0, 10, 10]], {1: 2, 2: 1}),
        ([[0, 1], [10, 1]], [[0, 10, 5], [0, 10, 5]], {1: 2}),
        ([[0, 1], [10, 1]], [[0, 10, 5]], {1: 3}),
        ([[0, 1], [10, 1]], [[0, 10, 5]], {1: 2, 2: 1}),
    ]
    for _ in range(25):
        n_points = rng.randint(0, 4)
        n_intervals = rng.randint(0, 3)
        points = [[rng.randint(0, 5), rng.randint(0, 2)] for _ in range(n_points)]
        intervals = []
        for _ in range(n_intervals):
            l = rng.randint(0, 5)
            r = rng.randint(l, 5)
            w = rng.randint(1, 5)
            intervals.append([l, r, w])
        colors = sorted({p[1] for p in points})
        demands = {c: rng.randint(0, 2) for c in colors}
        if rng.random() < 0.2:
            demands[rng.randint(0, 2)] = rng.randint(0, 1)
        cases.append((points, intervals, demands))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        points = [[rng.randint(0, 99), rng.randint(0, 49)] for _ in range(500)]
        intervals = [[0, 99, 1]]
        for _ in range(199):
            l = rng.randint(0, 99)
            r = rng.randint(l, 99)
            w = rng.randint(1, 1000)
            intervals.append([l, r, w])
        counts = {c: 0 for c in range(50)}
        for p in points:
            counts[p[1]] += 1
        demands = {c: min(counts[c], rng.randint(1, 3)) for c in range(50) if counts[c] > 0}
        cases.append((points, intervals, demands))
    return cases
