SPEC = '''
min_plus_convolution_vector_prefix_count(F, G, queries)

F and G are lists of affine functions given as [w, c], meaning f(x) = w*x + c.
queries is a list of nonnegative integers.

For each query x, compute, for every pair (f, g) with f in F and g in G,
    h(f, g, x) = min over integer t with 0 <= t <= x of
                 (f(t) + g(x - t)).
Let best(x) be the minimum of h(f, g, x) over all pairs (f, g).
Let best_count(x) be the number of pairs (f, g) whose h(f, g, x) equals best(x).

Return a list with one [best(x), best_count(x)] entry for each query, in the same order as queries.
If F or G is empty, best(x) is None and best_count(x) is 0.
If queries is empty, return [].

Rules:
- Only the given query points are evaluated; do not iterate over every integer in [0, max(queries)].
- All coefficients and query points are integers.
- 0 <= len(F), len(G) <= 300, 0 <= len(queries) <= 300.
- 0 <= x <= 10**9.
- -10**6 <= w, c, p, q <= 10**6.
- All arithmetic is exact integer arithmetic.
- The solution must handle the largest sizes in about a second.

Worked example:
F = [[1, 2], [3, 4]]
G = [[2, 5]]
queries = [2]
For f0(t)=t+2 and g(s)=2s+5:
h(f0, g, 2) = min(f0(0)+g(2), f0(1)+g(1), f0(2)+g(0)) = min(11, 10, 9) = 9.
For f1(t)=3t+4:
h(f1, g, 2) = min(13, 14, 15) = 13.
Thus best(2)=9 and best_count(2)=1.
Return [[9, 1]].
'''

ENTRY = "min_plus_convolution_vector_prefix_count"

def brute(F, G, queries):
    result = []
    for x in queries:
        best = None
        best_count = 0
        for f in F:
            w, c = f
            for g in G:
                p, q = g
                h = None
                for t in range(0, x + 1):
                    value = w * t + c + p * (x - t) + q
                    if h is None or value < h:
                        h = value
                if h is None:
                    continue
                if best is None or h < best:
                    best = h
                    best_count = 1
                elif h == best:
                    best_count += 1
        result.append([best, best_count])
    return result

def gen_small(rng):
    cases = [
        ([], [], [0, 1]),
        ([], [[1, 2]], [5]),
        ([[1, 2]], [], [5]),
        ([[1, 2]], [[3, 4]], []),
        ([[5, 7]], [[2, 3]], [0]),
        ([[1, 2]], [[3, 4]], [1]),
        ([[1, 0], [1, 0]], [[2, 0], [2, 0]], [2]),
        ([[10 ** 6, -10 ** 6]], [[-10 ** 6, 10 ** 6]], [3]),
        ([[0, 5]], [[0, 7]], [4]),
        ([[2, -3], [-4, 1]], [[1, 2], [5, -1]], [0, 1, 2]),
        ([[3, 3]], [[3, 3]], [2]),
        ([[1, 1], [2, 2], [3, 3]], [[1, 0], [2, 0]], [1, 2]),
        ([[-1, 10]], [[1, -10]], [3]),
        ([[4, -2]], [[4, -2]], [2]),
        ([[2, 0], [2, 0], [2, 0]], [[2, 0]], [3]),
        ([[1, 0]], [[1, 0], [1, 0], [1, 0]], [2]),
        ([[0, 0], [0, 0]], [[0, 0], [0, 0]], [5]),
        ([[2, 1], [-2, 1]], [[2, 1], [-2, 1]], [2]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        k = rng.randint(0, 4)
        F = [[rng.randint(-3, 3), rng.randint(-5, 5)] for _ in range(n)]
        G = [[rng.randint(-3, 3), rng.randint(-5, 5)] for _ in range(m)]
        queries = [rng.randint(0, 4) for _ in range(k)]
        cases.append((F, G, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        F = [[rng.randint(-10 ** 6, 10 ** 6), rng.randint(-10 ** 6, 10 ** 6)] for _ in range(300)]
        G = [[rng.randint(-10 ** 6, 10 ** 6), rng.randint(-10 ** 6, 10 ** 6)] for _ in range(300)]
        queries = [0, 1, 10 ** 9] + [rng.randint(0, 10 ** 9) for _ in range(297)]
        cases.append((F, G, queries))
    return cases
