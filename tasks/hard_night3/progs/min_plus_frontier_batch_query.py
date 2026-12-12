SPEC = '''min_plus_frontier_batch_query(lines, queries): lines is a nonempty list of (slope, intercept) integer pairs defining lines y = slope*x + intercept. queries is a list of integer x-coordinates. Return a list with one integer for each query: the minimum value of all lines at that x, i.e. the lower envelope. If queries is empty, return []. Rules: slopes, intercepts, and queries are integers; |slope|, |intercept|, and |query| are at most 10^9; 1 <= len(lines) <= 200000; 0 <= len(queries) <= 200000. The solution must handle the largest sizes in about one second. Ties are reported once as the common value. Worked example: lines=[(1,0),(-1,0),(2,-10)], queries=[-5,0,5]. Values: at -5, min(-5,5,-20)=-20; at 0, min(0,0,-10)=-10; at 5, min(5,-5,0)=-5. Return [-20,-10,-5].'''
ENTRY = "min_plus_frontier_batch_query"

def brute(lines, queries):
    result = []
    for x in queries:
        best = None
        for slope, intercept in lines:
            value = slope * x + intercept
            if best is None or value < best:
                best = value
        result.append(best)
    return result

def gen_small(rng):
    cases = [
        ([(1, 0)], [5]),
        ([(2, 3)], [0, 10, -7]),
        ([(1, 5), (1, 2)], [0, 100, -100]),
        ([(1, 0), (-1, 0)], [0, 5, -5]),
        ([(2, 1), (-2, 1)], [0, 10, -10]),
        ([(1, 0), (-1, 0)], [0]),
        ([(1, 2), (1, 2), (-1, 2)], [3]),
        ([(10**9, 10**9), (-10**9, -10**9)], [0, 1, -1]),
        ([(0, 10**9), (0, -10**9)], [100, -100]),
        ([(1, 2)], []),
        ([(3, 4), (-3, 4)], [2]),
        ([(5, -100), (-5, 100), (0, 0)], [0, 1, -1, 10, -10]),
        ([(1, 100), (2, 0), (3, -100)], [0, 50, 100]),
        ([(-2, 5), (-1, 5), (0, 5), (1, 5), (2, 5)], [-3, 0, 3]),
        ([(4, -1), (4, -2), (4, -3)], [7]),
        ([(1, 0), (2, -100), (3, -200)], [0, 10, 20]),
        ([(10, 0), (-10, 0), (0, -5)], [0, 100, -100]),
        ([(-1, -1), (1, -1)], [0, 1, -1]),
        ([(2, 2), (-2, 2), (0, -100)], [0, 5, -5]),
        ([(1, 1), (-1, 1), (2, -10), (-2, -10)], [-3, 0, 3]),
    ]
    for _ in range(10):
        lines = [(rng.randint(-3, 3), rng.randint(-5, 5)) for _ in range(rng.randint(1, 5))]
        queries = [rng.randint(-5, 5) for _ in range(rng.randint(0, 5))]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        lines = [(rng.randint(-1000, 1000), rng.randint(-10**9, 10**9)) for _ in range(200000)]
        queries = [rng.randint(-10**9, 10**9) for _ in range(200000)]
        cases.append((lines, queries))
    return cases
