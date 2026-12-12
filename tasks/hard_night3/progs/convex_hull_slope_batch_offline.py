SPEC = '''
convex_hull_slope_batch_offline(operations)

operations is a list of operations. Each operation is a tuple:
- ("add", m, b): add the line y = m*x + b to the current set. m and b are integers.
- ("query", x): ask for the y-value of the lower envelope of all lines added so far at x. x is an integer.

Return a list with one element for each query operation, in the order the queries appear. For a query with no lines added yet, return None. Otherwise return the integer minimum of m*x + b over all lines added so far.

Rules:
- Lines added later are included for later queries only.
- Duplicate lines are allowed.
- Parallel lines are allowed.
- Slopes, intercepts, and query x values are integers in [-1000000000, 1000000000].
- 1 <= len(operations) <= 300000.
- The number of add operations is at most 150000.
- The number of query operations is at most 150000.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
operations = [("add", 1, 0), ("add", -1, 2), ("query", 1), ("query", -1)]
returns [1, -1]
because at x = 1 the line values are 1 and 1, and at x = -1 they are -1 and 3.
'''

ENTRY = "convex_hull_slope_batch_offline"

def brute(operations):
    lines = []
    out = []
    for op in operations:
        if op[0] == "add":
            _, m, b = op
            lines.append((m, b))
        elif op[0] == "query":
            _, x = op
            if not lines:
                out.append(None)
            else:
                out.append(min(m * x + b for m, b in lines))
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        [],
        [("add", 1, 2)],
        [("query", 5)],
        [("add", 2, 3), ("query", 4)],
        [("add", 1, 0), ("add", 1, 0), ("query", 3)],
        [("add", 1, 5), ("add", 1, 2), ("query", 10)],
        [("add", 2, 0), ("add", 2, -1), ("query", 7)],
        [("add", -2, 10), ("add", 1, -3), ("query", 2)],
        [("add", 1000000000, 1000000000), ("add", -1000000000, -1000000000), ("query", 0)],
        [("query", 0), ("add", 1, 1), ("query", 0)],
        [("add", 0, 7), ("query", -100), ("query", 100)],
        [("add", 3, -4), ("add", -3, -4), ("query", 0), ("query", 10)],
        [("add", 5, 1), ("add", 5, 9), ("query", -2)],
        [("add", -1, 0), ("add", 0, 0), ("add", 1, 0), ("query", -1), ("query", 0), ("query", 1)],
    ]
    while len(cases) < 30:
        n = rng.randint(0, 9)
        ops = []
        for _ in range(n):
            if not ops or rng.random() < 0.5:
                ops.append(("add", rng.randint(-4, 4), rng.randint(-6, 6)))
            else:
                ops.append(("query", rng.randint(-6, 6)))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(150000):
            ops.append(("add", rng.randint(-1000000000, 1000000000), rng.randint(-1000000000, 1000000000)))
            ops.append(("query", rng.randint(-1000000000, 1000000000)))
        cases.append(ops)
    return [(ops,) for ops in cases]
