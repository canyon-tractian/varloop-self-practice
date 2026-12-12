import random

SPEC = '''
online_undo_prefix_threshold_query(n, operations)

You are given an integer n >= 1 and a list `operations` of length m >= 0.
Let P be a length-n integer array representing the current prefix sums, initialized to all zeros.

Operations are tuples:
- ("inc", l, r, delta): add `delta` to P[i] for every i with l <= i <= r, inclusive.
- ("undo",): undo the most recent "inc" operation, if any; otherwise do nothing.
- ("query", threshold): append True to the output iff every entry of P is <= threshold, otherwise append False.

Return a list of booleans, one per "query" operation, in the order the queries appear.

Rules:
- 0 <= l <= r < n.
- delta and threshold are integers.
- 1 <= n <= 60000 and 0 <= m <= 60000.
- -10^9 <= delta <= 10^9.
- -10^18 <= threshold <= 10^18.
- The solution must handle the largest sizes in about a second.

Worked example:
n = 4
operations = [
    ("inc", 0, 2, 5),
    ("query", 4),
    ("inc", 1, 3, 3),
    ("query", 8),
    ("undo",),
    ("query", 6),
]
Initially P = [0, 0, 0, 0].
After ("inc", 0, 2, 5): P = [5, 5, 5, 0].
Query threshold 4: max(P) = 5 > 4, append False.
After ("inc", 1, 3, 3): P = [5, 8, 8, 3].
Query threshold 8: max(P) = 8 <= 8, append True.
Undo the last inc: P = [5, 5, 5, 0].
Query threshold 6: max(P) = 5 <= 6, append True.
Return [False, True, True].
'''

ENTRY = "online_undo_prefix_threshold_query"


def brute(n, operations):
    p = [0] * n
    stack = []
    out = []
    for op in operations:
        kind = op[0]
        if kind == "inc":
            _, l, r, delta = op
            for i in range(l, r + 1):
                p[i] += delta
            stack.append((l, r, delta))
        elif kind == "undo":
            if stack:
                l, r, delta = stack.pop()
                for i in range(l, r + 1):
                    p[i] -= delta
        elif kind == "query":
            threshold = op[1]
            out.append(max(p) <= threshold)
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        (1, []),
        (1, [("query", 0)]),
        (1, [("query", -1)]),
        (3, [("inc", 0, 2, 2), ("query", 2)]),
        (3, [("inc", 0, 2, 2), ("query", 1)]),
        (3, [("inc", 0, 1, 5), ("query", 5)]),
        (3, [("inc", 0, 1, 5), ("query", 4)]),
        (3, [("inc", 0, 1, 5), ("undo",), ("query", 0)]),
        (3, [("undo",), ("query", 0)]),
        (2, [("inc", 0, 0, 10), ("inc", 1, 1, 20), ("query", 20)]),
        (2, [("inc", 0, 0, 10), ("inc", 1, 1, 20), ("query", 19)]),
        (4, [("inc", 1, 2, 7), ("query", 6)]),
        (4, [("inc", 1, 2, 7), ("query", 7)]),
        (4, [("inc", 0, 3, -5), ("query", 0)]),
        (4, [("inc", 0, 3, -5), ("query", -6)]),
        (5, [("inc", 0, 4, 1), ("inc", 0, 4, 1), ("query", 2)]),
        (5, [("inc", 0, 4, 1), ("inc", 0, 4, 1), ("undo",), ("query", 1)]),
        (5, [("inc", 0, 4, 1), ("inc", 0, 4, 1), ("undo",), ("undo",), ("query", 0)]),
        (6, [("inc", 2, 3, 100), ("query", 99)]),
        (6, [("inc", 2, 3, 100), ("query", 100)]),
        (2, [("inc", 0, 1, -100), ("query", -101)]),
        (2, [("inc", 0, 1, -100), ("query", -100)]),
        (3, [("inc", 0, 0, 5), ("inc", 2, 2, 5), ("query", 5)]),
        (3, [("inc", 0, 0, 5), ("inc", 2, 2, 6), ("query", 5)]),
        (3, [("inc", 0, 0, 5), ("inc", 2, 2, 6), ("undo",), ("query", 5)]),
    ]
    for _ in range(15):
        n = rng.randint(1, 6)
        m = rng.randint(0, 8)
        ops = []
        for _ in range(m):
            r = rng.random()
            if r < 0.45:
                l = rng.randint(0, n - 1)
                rr = rng.randint(l, n - 1)
                delta = rng.randint(-3, 3)
                ops.append(("inc", l, rr, delta))
            elif r < 0.8:
                ops.append(("query", rng.randint(-5, 10)))
            else:
                ops.append(("undo",))
        cases.append((n, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60000
        m = 60000
        ops = []
        for _ in range(m):
            r = rng.random()
            if r < 0.45:
                l = rng.randint(0, n - 1)
                rr = rng.randint(l, n - 1)
                delta = rng.randint(-10 ** 9, 10 ** 9)
                ops.append(("inc", l, rr, delta))
            elif r < 0.75:
                ops.append(("query", rng.randint(-10 ** 15, 10 ** 15)))
            else:
                ops.append(("undo",))
        cases.append((n, ops))
    return cases
