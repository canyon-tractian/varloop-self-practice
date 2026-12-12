SPEC = '''
li_chao_active_frontier_count(xs, lines, operations)

You are given n integer query points xs[0..n-1] and m integer-coefficient lines lines[j] = [a_j, b_j], representing f_j(x) = a_j*x + b_j. Initially every line and every point is active.

Operations are tuples:
- ("set", j, a, b): update line j's slope and intercept to a and b.
- ("line", j, flag): set line j active when flag is nonzero, otherwise inactive.
- ("point", i, flag): set point i active when flag is nonzero, otherwise inactive.
- ("query",): append one integer to the output.

For each ("query",), consider only active points i. Let A be the set of active lines and I the set of inactive lines. Define M_A as max_{j in A} f_j(xs[i]), or -infinity when A is empty, and M_I as max_{j in I} f_j(xs[i]), or -infinity when I is empty. Count point i iff M_A > M_I. Return a list of integers, one per ("query",) operation, in operation order.

Input limits: 0 <= n,m <= 1500, 0 <= len(operations) <= 6000, and x, a, b are integers in [-1000000, 1000000]. The largest inputs must be processed in about one second.

Worked example:
xs = [1, 2]
lines = [[1, 0], [-1, 10]]
operations = [("query",), ("line", 0, 0), ("query",), ("point", 0, 0), ("query",)]
Output: [2, 2, 1]
'''

ENTRY = "li_chao_active_frontier_count"

def brute(xs, lines, operations):
    lines = [list(map(int, line)) for line in lines]
    line_active = [True] * len(lines)
    point_active = [True] * len(xs)
    out = []
    for op in operations:
        if op[0] == "set":
            _, j, a, b = op
            lines[j] = [int(a), int(b)]
        elif op[0] == "line":
            _, j, flag = op
            line_active[j] = bool(flag)
        elif op[0] == "point":
            _, i, flag = op
            point_active[i] = bool(flag)
        elif op[0] == "query":
            count = 0
            for i, x in enumerate(xs):
                if not point_active[i]:
                    continue
                max_active = None
                max_inactive = None
                for j, (a, b) in enumerate(lines):
                    value = a * x + b
                    if line_active[j]:
                        if max_active is None or value > max_active:
                            max_active = value
                    else:
                        if max_inactive is None or value > max_inactive:
                            max_inactive = value
                if max_active is not None and (max_inactive is None or max_active > max_inactive):
                    count += 1
            out.append(count)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        ([], [], [("query",)]),
        ([], [[1, 2]], [("query",), ("line", 0, 0), ("query",)]),
        ([5], [], [("query",)]),
        ([5], [[2, 3]], [("query",)]),
        ([0], [[0, 7], [0, 7]], [("query",)]),
        ([-3, 4], [[1, 0], [-1, 0]], [("query",)]),
        ([10], [[1000000, 1000000], [-1000000, -1000000]], [("query",)]),
        ([1, 2, 3], [[1, 0], [2, -1], [-1, 5]], [("set", 0, 5, -2), ("query",), ("line", 1, 0), ("query",), ("point", 1, 0), ("query",)]),
        ([0, 0, 0], [[1, 0], [1, 0], [-1, 0]], [("query",)]),
        ([-1000000, 1000000], [[1000000, 1000000], [-1000000, 1000000]], [("query",)]),
        ([7], [[3, 4]], [("line", 0, 0), ("query",), ("line", 0, 1), ("query",)]),
        ([2], [[1, 1], [1, 1]], [("line", 0, 0), ("query",), ("line", 1, 0), ("query",)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        xs = [rng.randint(-5, 5) for _ in range(n)]
        lines = [[rng.randint(-3, 3), rng.randint(-5, 5)] for _ in range(m)]
        ops = []
        for _ in range(rng.randint(0, 7)):
            choice = rng.choice(["set", "line", "point", "query"])
            if choice == "set" and m:
                ops.append(("set", rng.randrange(m), rng.randint(-3, 3), rng.randint(-5, 5)))
            elif choice == "line" and m:
                ops.append(("line", rng.randrange(m), rng.randint(0, 1)))
            elif choice == "point" and n:
                ops.append(("point", rng.randrange(n), rng.randint(0, 1)))
            else:
                ops.append(("query",))
        cases.append((xs, lines, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        m = 1500
        xs = [rng.randint(-1000000, 1000000) for _ in range(n)]
        lines = [[rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)] for _ in range(m)]
        ops = []
        for _ in range(6000):
            r = rng.random()
            if r < 0.25:
                ops.append(("set", rng.randrange(m), rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)))
            elif r < 0.45:
                ops.append(("line", rng.randrange(m), rng.randint(0, 1)))
            elif r < 0.65:
                ops.append(("point", rng.randrange(n), rng.randint(0, 1)))
            else:
                ops.append(("query",))
        cases.append((xs, lines, ops))
    return cases
