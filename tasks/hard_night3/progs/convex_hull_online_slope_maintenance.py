import random

SPEC = '''
convex_hull_online_slope_maintenance(operations)

You are given a sequence of operations. Maintain a set of lines y = m*x + b. current_x starts at 0.

Operations:
- ("add", m, b): insert the line y = m*x + b into the set.
- ("rotate", delta): set current_x = current_x + delta.
- ("query",): append to the answer list the value at current_x of the upper envelope of all inserted lines, namely max over inserted lines of m*current_x + b. If no line has been inserted, append None.

Return a list of answers in query order.

Limits: at most 150,000 operations per test; at most 100,000 inserted lines; at most 100,000 queries; m, b, and delta are integers with absolute value at most 1,000,000; current_x remains an integer with absolute value at most 10^12. The solution must handle the largest sizes in about one second.

Worked example:
operations = [("add", 1, 0), ("add", -1, 10), ("rotate", 2), ("query",), ("rotate", -5), ("query",)]
current_x becomes 2, then the line values are 2 and 8, so the answer is 8.
current_x becomes -3, then the line values are -3 and 13, so the answer is 13.
Return [8, 13].
'''

ENTRY = "convex_hull_online_slope_maintenance"

def brute(operations):
    lines = []
    current_x = 0
    answers = []
    for op in operations:
        if op[0] == "add":
            _, m, b = op
            lines.append((m, b))
        elif op[0] == "rotate":
            _, delta = op
            current_x += delta
        elif op[0] == "query":
            if not lines:
                answers.append(None)
            else:
                answers.append(max(m * current_x + b for m, b in lines))
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        [],
        [("query",)],
        [("add", 1, 2), ("query",)],
        [("add", 1, 2), ("rotate", 3), ("query",)],
        [("add", 1, 0), ("add", -1, 10), ("rotate", 2), ("query",), ("rotate", -5), ("query",)],
        [("add", 1, 0), ("add", -1, 0), ("query",)],
        [("add", 1, 0), ("add", -1, 4), ("rotate", 2), ("query",)],
        [("add", 1000000, 1000000), ("add", -1000000, -1000000), ("query",)],
        [("add", 2, 5), ("rotate", -3), ("query",)],
        [("add", 0, 7), ("rotate", 100), ("query",)],
        [("add", 5, -3), ("add", 5, -1), ("query",)],
        [("add", -7, 9), ("rotate", -11), ("query",), ("rotate", 11), ("query",)],
    ]
    while len(cases) < 25:
        ops = []
        for _ in range(rng.randint(0, 12)):
            kind = rng.choice(["add", "rotate", "query"])
            if kind == "add":
                ops.append(("add", rng.randint(-5, 5), rng.randint(-5, 5)))
            elif kind == "rotate":
                ops.append(("rotate", rng.randint(-4, 4)))
            else:
                ops.append(("query",))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    out = []
    for _ in range(3):
        ops = []
        for _ in range(60000):
            ops.append(("add", rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)))
        for _ in range(45000):
            ops.append(("rotate", rng.randint(-1000, 1000)))
            ops.append(("query",))
        out.append((ops,))
    return out
