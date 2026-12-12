SPEC = '''line_cost_min_at_query_points(lines, queries): lines is a list of [m, c] integer pairs, meaning y = m*x + c. queries is a list of integers x. Return a list of integers, one per query, containing the minimum y among all lines at that x. All m, c, and x are integers. There is at least one line. Duplicate lines and duplicate queries are allowed. Ties are allowed; return the common minimum value. Input size: up to 200,000 lines and 200,000 queries; |m|, |c|, and |x| are at most 1,000,000,000; the minimum y at any query fits in a signed 64-bit integer. The solution must process the largest inputs in about one second. Use exact integer arithmetic; do not use floating point to decide comparisons. Worked example: lines = [[2, 1], [-2, 5]], queries = [0, 1, 2]. At x=0 the values are [1, 5], so the minimum is 1. At x=1 the values are [3, 3], so the minimum is 3. At x=2 the values are [5, 1], so the minimum is 1. Return [1, 3, 1].'''

ENTRY = "line_cost_min_at_query_points"

def brute(lines, queries):
    out = []
    for x in queries:
        best = None
        for m, c in lines:
            y = m * x + c
            if best is None or y < best:
                best = y
        out.append(best)
    return out

def gen_small(rng):
    cases = [
        ([[1, 0]], [0]),
        ([[1, 0]], [-5, 0, 7]),
        ([[0, 5]], [-10, 0, 10]),
        ([[2, 1], [-2, 5]], [0, 1, 2]),
        ([[1, 2], [1, 2]], [3]),
        ([[1, 2], [1, 3]], [3]),
        ([[-1, 0], [1, 0]], [-2, -1, 0, 1, 2]),
        ([[3, -4], [-3, -4]], [0, 1, 2]),
        ([[5, 100], [-5, -100]], [-10, 0, 10]),
        ([[10**9, 10**9], [-10**9, 10**9]], [0, 1]),
        ([[10**9, -10**9], [-10**9, 10**9]], [-1, 0, 1]),
        ([[2, 0], [-2, 0]], [0]),
        ([[1, 1], [-1, 1]], [0]),
        ([[1, 0], [2, 100]], [-100]),
        ([[1, 0], [-1, 10]], [1, 1, 1]),
        ([[1, 2]], []),
        ([[7, 8]], [-3]),
        ([[1, 5], [-1, 5]], [0]),
        ([[0, -7], [1, 100]], [100]),
        ([[0, 7], [-1, -100]], [100]),
        ([[4, -2], [-4, -2]], [-3, -1, 0, 2, 4]),
        ([[-2, 3], [3, -2]], [-2, 0, 2]),
    ]
    for _ in range(6):
        n = rng.randint(1, 4)
        q = rng.randint(1, 5)
        lines = [[rng.randint(-5, 5), rng.randint(-10, 10)] for _ in range(n)]
        queries = [rng.randint(-8, 8) for _ in range(q)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        lines = [[rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)] for _ in range(n)]
        queries = [rng.randint(-10**9, 10**9) for _ in range(q)]
        cases.append((lines, queries))
    return cases
