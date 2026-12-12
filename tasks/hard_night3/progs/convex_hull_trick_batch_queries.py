SPEC = '''
convex_hull_trick_batch_queries(lines, queries)

You are given `lines`, a list of `n` lines, each line given as a tuple `(slope, intercept)` and representing y = slope * x + intercept. You are given `queries`, a list of `m` integer query points x.

For each query point x, compute the value of every line at x and choose the line with the maximal value. If several lines attain the maximal value, choose the line with the smallest 0-based index. Return a list of length m containing the chosen line index for each query, in the order of `queries`.

Rules:
- `lines` may be empty; then return a list of `None` of length len(queries).
- `queries` may be empty; return [].
- Slopes and intercepts are integers. Query points are integers. Values may be large; use exact integer arithmetic.
- Duplicate lines are allowed; ties are broken by smallest index.
- Input size limits: 0 <= n <= 100000, 0 <= m <= 100000. Slopes and intercepts are integers in [-10^9, 10^9], and query points are integers in [-10^9, 10^9]. A solution must handle the largest inputs in about a second.

Example:
lines = [(1, 0), (-1, 5), (2, -10)]
queries = [0, 3, -2]
returns [1, 0, 1]
'''

ENTRY = "convex_hull_trick_batch_queries"

def brute(lines, queries):
    result = []
    for x in queries:
        best_value = None
        best_index = None
        for i, (slope, intercept) in enumerate(lines):
            value = slope * x + intercept
            if best_value is None or value > best_value:
                best_value = value
                best_index = i
        result.append(best_index)
    return result

def gen_small(rng):
    cases = [
        ([], [0, 1, 2]),
        ([(1, 0)], []),
        ([(1, 0)], [0, 5, -5]),
        ([(1, 0), (1, 0)], [0, 10]),
        ([(1, 0), (-1, 0)], [0, 1, -1]),
        ([(2, -10), (1, 0), (-1, 5)], [0, 3, -2]),
        ([(0, 5), (0, 3)], [10, -10]),
        ([(5, -100), (-5, 100)], [0, 20, -20]),
        ([(3, 1), (3, 2), (3, 0)], [0, 100]),
        ([(1, 100), (2, 0), (3, -100)], [0, 50, 100]),
        ([(1, 0), (2, -100), (3, -200)], [0, 10, 20]),
        ([(1, 0), (2, -100), (3, -200)], [0, 100, 1000]),
        ([(-2, 10), (-1, 0), (0, -5), (1, 0), (2, 10)], [-10, 0, 10]),
        ([(10, -1000), (-10, 1000)], [0, 50, -50]),
        ([(1, -100), (1, -50), (1, -150)], [0, 100]),
        ([(0, 0), (0, -1), (0, -2)], [5, -5]),
        ([(1, 0), (1, 1), (1, 2)], [0, 100]),
        ([(2, 0), (1, 100), (0, 200)], [0, 50, 100]),
        ([(5, 0), (4, 10), (3, 20)], [0, 10, 20]),
        ([(1, 0), (2, -1), (3, -2)], [0, 1, 2]),
        ([(1, 0), (2, -100), (3, -1000)], [0, 10, 100]),
        ([(1, 0), (2, 0), (3, 0)], [0, 1, 2]),
        ([(1, 0), (2, 0), (3, 0)], [-1, -2, -3]),
        ([(1, 0), (2, 0), (3, 0)], [0, 0, 0]),
        ([(7, -3), (-4, 8), (0, 1)], [-3, 0, 4]),
    ]
    for _ in range(6):
        n = rng.randint(1, 5)
        m = rng.randint(0, 5)
        lines = [(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(n)]
        queries = [rng.randint(-5, 5) for _ in range(m)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        m = 100000
        lines = [(rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)) for _ in range(n)]
        queries = [rng.randint(-10**9, 10**9) for _ in range(m)]
        cases.append((lines, queries))
    return cases
