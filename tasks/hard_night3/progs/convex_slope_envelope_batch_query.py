SPEC = '''
convex_slope_envelope_batch_query(functions, queries)

You are given many convex piecewise-linear functions and a batch of query points.
Each function is represented by its breakpoints as a list of [x, y] pairs.
The x-coordinates are strictly increasing and at least two breakpoints are given.
The function is convex: the slope between consecutive breakpoints is nondecreasing.
Outside the first and last breakpoints, the function is extrapolated linearly using
the first and last segment slopes.

For a query x, compute f(x) for every function and return the minimum value.
Return a list of the same length as queries. If functions is empty, return a list
of None values. Return plain numbers; do not round.

Input limits:
- len(functions) <= 2000
- each function has 2 to 60 breakpoints
- total breakpoints across all functions <= 100000
- len(queries) <= 50000
- x coordinates are within [-1000000, 1000000]
- y coordinates are within [-1000000000000, 1000000000000]
- slopes may be negative, zero, or positive

The solution must handle the largest sizes in about a second.

Worked example:
functions = [
    [[0, 0], [10, 10]],
    [[0, 8], [10, 10]],
]
queries = [5, 20, -10]
returns [5, 12, -10]
'''

ENTRY = "convex_slope_envelope_batch_query"


def _eval_function(points, x):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    n = len(xs)
    if x <= xs[0]:
        slope = (ys[1] - ys[0]) / (xs[1] - xs[0])
        return ys[0] + slope * (x - xs[0])
    if x >= xs[-1]:
        slope = (ys[-1] - ys[-2]) / (xs[-1] - xs[-2])
        return ys[-1] + slope * (x - xs[-1])
    i = bisect.bisect_right(xs, x) - 1
    if i < 0:
        i = 0
    if i >= n - 1:
        i = n - 2
    x0, x1 = xs[i], xs[i + 1]
    y0, y1 = ys[i], ys[i + 1]
    if x == x0:
        return y0
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def brute(functions, queries):
    if not functions:
        return [None for _ in queries]
    out = []
    for q in queries:
        best = None
        for f in functions:
            v = _eval_function(f, q)
            if best is None or v < best:
                best = v
        out.append(best)
    return out


def _random_convex_function(rng, n_points):
    xs = [0]
    for _ in range(n_points - 1):
        xs.append(xs[-1] + rng.randint(1, 4))
    slopes = sorted(rng.randint(-3, 4) for _ in range(n_points - 1))
    ys = [rng.randint(-5, 5)]
    for i in range(n_points - 1):
        ys.append(ys[-1] + slopes[i] * (xs[i + 1] - xs[i]))
    return list(zip(xs, ys))


def gen_small(rng):
    tuples = [
        ([], [0, 1, -1]),
        ([[[0, 0], [10, 10]]], [5]),
        ([[[0, 0], [10, 10]]], [0, 10, 20, -10]),
        ([[[0, 0], [10, 10]], [[0, 0], [10, 10]]], [5]),
        ([[[0, 5], [10, 5]]], [-100, 0, 5, 10, 100]),
        ([[[0, 0], [1, 1], [2, 4]]], [0, 1, 2, 3]),
        ([[[0, 0], [2, 1], [4, 4]]], [1, 3, 4, 5]),
        ([[[-10, 100], [0, 0], [10, 100]]], [-20, -10, 0, 10, 20]),
    ]
    for _ in range(30):
        n_functions = rng.randint(1, 4)
        functions = [_random_convex_function(rng, rng.randint(2, 5)) for _ in range(n_functions)]
        queries = [rng.randint(-20, 30) for _ in range(rng.randint(1, 8))]
        tuples.append((functions, queries))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        functions = []
        for _ in range(2000):
            n = 50
            xs = [i * 10 for i in range(n)]
            slopes = sorted(rng.randint(-2, 3) for _ in range(n - 1))
            ys = [rng.randint(-100, 100)]
            for i in range(n - 1):
                ys.append(ys[-1] + slopes[i] * (xs[i + 1] - xs[i]))
            functions.append(list(zip(xs, ys)))
        queries = [rng.randint(-200, 700) for _ in range(50000)]
        tuples.append((functions, queries))
    return tuples
