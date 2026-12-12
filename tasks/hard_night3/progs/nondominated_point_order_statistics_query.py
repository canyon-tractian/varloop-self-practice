import random

SPEC = '''
nondominated_point_order_statistics_query(points, queries)

points is a list of n triples [x, y, w], where x, y, w are integers.
A point i dominates a different point j iff
  x_i <= x_j and y_i <= y_j and w_i <= w_j and (x_i, y_i, w_i) != (x_j, y_j, w_j).
A point is nondominated iff no other point dominates it.

queries is a list of m tuples [x1, y1, x2, y2, k], with x1 <= x2, y1 <= y2, and k >= 1.
For each query, select points whose coordinates lie in the inclusive rectangle
  x1 <= x <= x2 and y1 <= y <= y2.
Among the selected nondominated points, order them by (x, y, w, original index).
Return a list of m results, one per query, in query order. Each result is
  [count, kth]
where count is the number of selected nondominated points and kth is
  [x, y, w]
of the kth ordered point, or None if k is greater than count.

Limits: 0 <= n <= 30000, 0 <= m <= 3000, coordinates and weights are in [-1000000000, 1000000000], and 1 <= k <= 1000000000. The solution must handle the largest sizes in about a second.

Worked example:
points = [[1, 2, 5], [1, 2, 6], [2, 2, 5], [3, 3, 1]]
queries = [[0, 0, 10, 10, 1], [0, 0, 10, 10, 2], [0, 0, 2, 2, 1]]
returns = [[1, [3, 3, 1]], [1, None], [0, None]]
'''

ENTRY = "nondominated_point_order_statistics_query"


def brute(points, queries):
    n = len(points)
    dominated = [False] * n
    for i in range(n):
        xi, yi, wi = points[i]
        for j in range(n):
            if i == j:
                continue
            xj, yj, wj = points[j]
            if xi <= xj and yi <= yj and wi <= wj and (xi, yi, wi) != (xj, yj, wj):
                dominated[j] = True
                break
    nondominated = [i for i in range(n) if not dominated[i]]
    out = []
    for q in queries:
        x1, y1, x2, y2, k = q
        arr = []
        for i in nondominated:
            x, y, w = points[i]
            if x1 <= x <= x2 and y1 <= y <= y2:
                arr.append((x, y, w, i))
        arr.sort(key=lambda t: (t[0], t[1], t[2], t[3]))
        count = len(arr)
        if 1 <= k <= count:
            x, y, w, _ = arr[k - 1]
            kth = [x, y, w]
        else:
            kth = None
        out.append([count, kth])
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([], [[0, 0, 10, 10, 1]]),
        ([[5, 5, 5]], [[0, 0, 10, 10, 1]]),
        ([[5, 5, 5]], [[0, 0, 10, 10, 2]]),
        ([[5, 5, 5], [5, 5, 5]], [[0, 0, 10, 10, 1], [0, 0, 10, 10, 2], [0, 0, 10, 10, 3]]),
        ([[1, 1, 1], [2, 2, 2], [3, 3, 3]], [[0, 0, 10, 10, 1]]),
        ([[1, 1, 5], [1, 1, 6]], [[0, 0, 10, 10, 1]]),
        ([[1, 1, 5], [1, 1, 5]], [[0, 0, 10, 10, 1], [0, 0, 10, 10, 2]]),
        ([[1, 1, 1], [5, 5, 5]], [[2, 2, 10, 10, 1]]),
        ([[1, 1, 1], [5, 5, 5]], [[0, 0, 10, 10, 1]]),
        ([[1, 2, 3], [2, 1, 3], [2, 2, 4]], [[0, 0, 10, 10, 1], [0, 0, 10, 10, 2], [0, 0, 10, 10, 3]]),
        ([[1, 1, 10], [1, 1, 1], [1, 1, 5]], [[0, 0, 10, 10, 1]]),
        ([[1, 1, 1], [1, 2, 1], [2, 1, 1], [2, 2, 1]], [[0, 0, 10, 10, 1], [0, 0, 10, 10, 2], [0, 0, 10, 10, 3], [0, 0, 10, 10, 4]]),
        ([[3, 3, 3], [1, 1, 1], [2, 2, 2]], [[1, 1, 2, 2, 1]]),
        ([[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 1, 1]], [[0, 0, 1, 1, 1]]),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        points = [[rng.randint(1, 4), rng.randint(1, 4), rng.randint(1, 4)] for _ in range(n)]
        m = rng.randint(0, 4)
        queries = []
        for _ in range(m):
            x1, x2 = sorted((rng.randint(1, 4), rng.randint(1, 4)))
            y1, y2 = sorted((rng.randint(1, 4), rng.randint(1, 4)))
            queries.append([x1, y1, x2, y2, rng.randint(1, 3)])
        cases.append((points, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        points = [[rng.randint(1, 1000), rng.randint(1, 1000), rng.randint(1, 1000)] for _ in range(30000)]
        queries = []
        for _ in range(3000):
            x1, x2 = sorted((rng.randint(1, 1000), rng.randint(1, 1000)))
            y1, y2 = sorted((rng.randint(1, 1000), rng.randint(1, 1000)))
            queries.append([x1, y1, x2, y2, rng.randint(1, 50)])
        cases.append((points, queries))
    return cases
