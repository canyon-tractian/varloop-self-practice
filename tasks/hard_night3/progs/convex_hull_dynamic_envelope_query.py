import random

SPEC = '''
convex_hull_dynamic_envelope_query(lines, queries)

Maintain the lower envelope of affine lines under insertions and answer minimum-cost queries at many query x-coordinates.

Input:
- lines: a list of (slope, intercept) tuples, inserted in the given order. slope and intercept are integers.
- queries: a list of integer x-coordinates.

Output:
- a list of the same length as queries. For each query x, return the minimum value of slope*x + intercept over all inserted lines.
- If lines is empty, return None for every query.
- Ties are allowed; return the common minimal value.

Rules:
- No deletions are supported.
- All slopes, intercepts, and query x-coordinates are integers in [-10^9, 10^9].
- Up to 200,000 lines and 200,000 queries may be given.
- The solution must handle the largest inputs in about one second.

Worked example:
lines = [(1, 10), (2, 0), (3, -5)]
queries = [0, 5, 10]
Returns [-5, 10, 20]
because at x=0 the values are 10, 0, -5; at x=5 they are 15, 10, 10; at x=10 they are 20, 20, 25.
'''

ENTRY = "convex_hull_dynamic_envelope_query"

def brute(lines, queries):
    ans = []
    for x in queries:
        if not lines:
            ans.append(None)
            continue
        best = None
        for a, b in lines:
            v = a * x + b
            if best is None or v < best:
                best = v
        ans.append(best)
    return ans

def gen_small(rng):
    cases = [
        ([], [0, 1, -3]),
        ([], []),
        ([(1, 2)], [0, 5, -7]),
        ([(1, 0), (1, 5)], [3, -2]),
        ([(1, 10), (2, 0), (3, -5)], [0, 5, 10]),
        ([(1, 0), (2, -5)], [5]),
        ([(-2, 100), (3, -50)], [0, 10, -10]),
        ([(0, 7), (5, -3)], [100, -100]),
        ([(10**9, -10**9)], [10**9, -10**9]),
        ([(1, 1), (2, 2), (3, 3), (4, 4)], [1, 2, 3, 4]),
        ([(2, 0), (1, 10)], [10]),
        ([(-1, 0), (-1, 100), (0, -5)], [0, 1]),
    ]
    while len(cases) < 30:
        m = rng.randint(0, 6)
        q = rng.randint(0, 6)
        lines = [(rng.randint(-5, 5), rng.randint(-10, 10)) for _ in range(m)]
        queries = [rng.randint(-10, 10) for _ in range(q)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 200000
        q = 200000
        lines = [(rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)) for _ in range(m)]
        queries = [rng.randint(-10**9, 10**9) for _ in range(q)]
        cases.append((lines, queries))
    return cases
