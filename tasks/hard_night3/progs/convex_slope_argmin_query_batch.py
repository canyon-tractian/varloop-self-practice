import bisect

SPEC = '''
convex_slope_argmin_query_batch(xs, ys, queries)

You are given a convex piecewise-linear function f on integer points.

- xs is a list of n integers, strictly increasing.
- ys is a list of n integers, where f(xs[i]) = ys[i].
- The slope between consecutive breakpoints xs[i] and xs[i+1] is
  (ys[i+1] - ys[i]) / (xs[i+1] - xs[i]), and these slopes are nondecreasing.
- For an integer x with xs[i] <= x <= xs[i+1], f(x) is linear interpolation:
  ys[i] + (ys[i+1] - ys[i]) * (x - xs[i]) / (xs[i+1] - xs[i]).
- queries is a list of [l, r] integer intervals such that
  xs[0] <= l <= r <= xs[-1].

For each query [l, r], find the leftmost integer x in [l, r] that minimizes f(x).
Return a list of integers, one per query, in the same order as queries.
If several integers attain the minimum, return the smallest one.

Limits: 2 <= n <= 200000; 0 <= len(queries) <= 200000;
xs[0] and xs[-1] are integers in [0, 10^9]; ys are integers with absolute value at most 10^18.
The solution must handle the largest sizes in about one second.

Worked example:
xs = [0, 1, 2, 3]
ys = [3, 1, 1, 3]
queries = [[0, 3], [1, 2], [2, 3]]
returns [1, 1, 2]
'''

ENTRY = "convex_slope_argmin_query_batch"

def brute(xs, ys, queries):
    def f(x):
        if x <= xs[0]:
            return ys[0]
        if x >= xs[-1]:
            return ys[-1]
        i = bisect.bisect_right(xs, x) - 1
        if i < 0:
            return ys[0]
        if i >= len(xs) - 1:
            return ys[-1]
        x0, x1 = xs[i], xs[i + 1]
        y0, y1 = ys[i], ys[i + 1]
        if x == x0:
            return y0
        if x == x1:
            return y1
        return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

    out = []
    for query in queries:
        l, r = query
        best_x = l
        best_y = f(l)
        for x in range(l, r + 1):
            y = f(x)
            if y < best_y:
                best_y = y
                best_x = x
        out.append(best_x)
    return out

def gen_small(rng):
    return [
        ([0, 1, 2], [2, 0, 2], []),
        ([0, 1, 2], [2, 0, 2], [[0, 2]]),
        ([0, 1, 2], [2, 0, 2], [[0, 0], [2, 2], [1, 1]]),
        ([0, 1, 2, 3], [3, 1, 1, 3], [[0, 3]]),
        ([0, 1, 2, 3], [3, 1, 1, 3], [[1, 2]]),
        ([0, 1, 2, 3], [3, 1, 1, 3], [[0, 1], [2, 3]]),
        ([0, 10], [100, 0], [[0, 10]]),
        ([0, 10], [100, 0], [[5, 10]]),
        ([0, 10], [0, 100], [[0, 10]]),
        ([0, 1, 2, 3, 4], [10, 5, 2, 5, 10], [[0, 4]]),
        ([0, 1, 2, 3, 4], [10, 5, 2, 5, 10], [[0, 2]]),
        ([0, 1, 2, 3, 4], [10, 5, 2, 5, 10], [[2, 4]]),
        ([0, 1, 2, 3, 4], [10, 5, 2, 5, 10], [[0, 1], [3, 4]]),
        ([0, 2, 4], [8, 0, 8], [[0, 4]]),
        ([0, 2, 4], [8, 0, 8], [[0, 2]]),
        ([0, 2, 4], [8, 0, 8], [[2, 4]]),
        ([0, 2, 4], [8, 0, 8], [[0, 1], [3, 4]]),
        ([0, 1, 2], [0, 5, 10], [[0, 2]]),
        ([0, 1, 2], [10, 5, 0], [[0, 2]]),
        ([0, 1, 2, 3], [0, 1, 3, 6], [[0, 3]]),
        ([0, 1, 2, 3], [6, 3, 1, 0], [[0, 3]]),
        ([0, 1, 2, 3], [0, 0, 1, 2], [[0, 3]]),
        ([0, 1, 2, 3], [2, 1, 1, 1], [[0, 3]]),
        ([0, 1, 2, 3], [2, 1, 1, 1], [[1, 3]]),
        ([0, 1, 2, 3], [2, 1, 1, 1], [[2, 3]]),
        ([0, 1, 2, 3], [2, 1, 1, 1], [[0, 0]]),
        ([0, 1, 2, 3], [2, 1, 1, 1], [[3, 3]]),
        ([0, 1, 2, 3], [2, 1, 1, 1], [[0, 3], [1, 2], [2, 3]]),
        ([0, 5, 10], [50, 0, 50], [[0, 10]]),
        ([0, 5, 10], [50, 0, 50], [[0, 5]]),
        ([0, 5, 10], [50, 0, 50], [[5, 10]]),
    ]

def gen_large(rng):
    n = 200000
    xs = list(range(n))
    ys = [i * i for i in range(n)]
    out = []
    for _ in range(3):
        queries = []
        for _ in range(200000):
            l = rng.randrange(0, n)
            r = rng.randrange(l, n)
            queries.append([l, r])
        out.append((xs, ys, queries))
    return out
