SPEC = '''
offline_convex_envelope_monotone_guard_batch(lines, queries)

lines: list of (slope, intercept) tuples. slope and intercept are integers.
queries: list of (x, guard) tuples. x and guard are integers.
For each query, consider only lines with slope <= guard. Return the minimum value of slope * x + intercept over those lines. If no line is eligible, return None.
Return a list with the same length as queries, in query order.

Constraints: 0 <= len(lines) <= 20000, 0 <= len(queries) <= 20000. Slopes are in [0, 100000], intercepts in [-10^9, 10^9], x in [-10^9, 10^9], and guard in [-1, 100000]. Duplicate slopes are allowed; for the same slope, the smaller intercept dominates. Brute force is far too slow at the limits.

Worked example:
lines = [(1, 10), (2, 0), (3, 5)]
queries = [(0, 3), (10, 1), (10, 2), (-5, 2), (100, 0)]
returns [0, 20, 20, -10, None]
'''

ENTRY = "offline_convex_envelope_monotone_guard_batch"

def brute(lines, queries):
    out = []
    for x, guard in queries:
        best = None
        for s, b in lines:
            if s <= guard:
                v = s * x + b
                if best is None or v < best:
                    best = v
        out.append(best)
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 5)]),
        ([(3, 4)], []),
        ([(3, 4)], [(2, 2)]),
        ([(3, 4)], [(2, 3)]),
        ([(2, 1), (2, 3)], [(4, 2)]),
        ([(1, 100), (2, 0), (3, 50)], [(0, 3), (10, 2), (-10, 1)]),
        ([(0, 5)], [(7, 0)]),
        ([(5, -100), (1, 0)], [(100, 1)]),
        ([(1, 0), (2, -100)], [(-100, 2)]),
        ([(4, 8)], [(-3, 4)]),
        ([(1, 5), (2, 5), (3, 5)], [(1, 3), (1, 1)]),
        ([(2, 0), (2, 10), (2, -5)], [(3, 2)]),
        ([(10, 0)], [(0, 9)]),
    ]
    for _ in range(16):
        n = rng.randint(0, 4)
        m = rng.randint(0, 5)
        lines = [(rng.randint(0, 5), rng.randint(-10, 10)) for _ in range(n)]
        queries = [(rng.randint(-5, 5), rng.randint(-1, 6)) for _ in range(m)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        m = 20000
        slopes = list(range(n))
        rng.shuffle(slopes)
        lines = [(s, rng.randint(-10**9, 10**9)) for s in slopes]
        queries = [(rng.randint(-10**9, 10**9), rng.randint(-1, n - 1)) for _ in range(m)]
        cases.append((lines, queries))
    return cases
