import random

SPEC = '''
order_statistics_operation_list_queries(operations)

You are given a dynamic set of integers and a list of operations. Process the operations in order and return a list of query results, in the order the query operations appear. Insert and delete operations produce no output.

Operation forms:
- ("insert", x): insert integer x into the set. Inserting an already-present value changes nothing.
- ("delete", x): remove x from the set if present. Deleting a missing value changes nothing.
- ("rank", x): return the number of current set elements strictly less than x.
- ("select", k): return the k-th smallest current set element, using 1-based indexing. If k is not between 1 and the current set size, return None.
- ("range_min", lo, hi): return the minimum current set element v such that lo <= v <= hi. If there is no such element, return None. lo <= hi.

Return value: a list of integers or None, one entry for each rank/select/range_min operation, in operation order.

Input size limits: operations has at most 150000 entries. Integer values are between -10^9 and 10^9. For select, k is between 1 and 150000. For range_min, lo and hi are between -10^9 and 10^9 and lo <= hi. The largest inputs must be handled in about one second.

Worked example:
operations = [("insert", 5), ("insert", 1), ("insert", 3), ("rank", 3), ("select", 2), ("range_min", 2, 4), ("delete", 3), ("select", 2)]
Output: [1, 3, 3, 5]
'''

ENTRY = "order_statistics_operation_list_queries"


def brute(operations):
    s = set()
    out = []
    for op in operations:
        kind = op[0]
        if kind == "insert":
            s.add(op[1])
        elif kind == "delete":
            s.discard(op[1])
        elif kind == "rank":
            x = op[1]
            out.append(sum(1 for v in s if v < x))
        elif kind == "select":
            k = op[1]
            arr = sorted(s)
            out.append(arr[k - 1] if 1 <= k <= len(arr) else None)
        elif kind == "range_min":
            lo, hi = op[1], op[2]
            vals = [v for v in s if lo <= v <= hi]
            out.append(min(vals) if vals else None)
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        [],
        [("insert", 5)],
        [("insert", 5), ("rank", 5)],
        [("insert", 5), ("rank", 6)],
        [("insert", 5), ("rank", 4)],
        [("insert", 5), ("select", 1)],
        [("insert", 5), ("select", 2)],
        [("insert", 5), ("delete", 5), ("select", 1)],
        [("insert", 5), ("delete", 9), ("rank", 10)],
        [("insert", 1), ("insert", 2), ("insert", 3), ("select", 2)],
        [("insert", 1), ("insert", 2), ("insert", 3), ("rank", 2)],
        [("insert", 1), ("insert", 2), ("insert", 3), ("range_min", 2, 3)],
        [("insert", 1), ("insert", 2), ("insert", 3), ("range_min", 4, 5)],
        [("insert", 10**9), ("rank", 10**9)],
        [("insert", -10**9), ("rank", -10**9)],
        [("insert", -10**9), ("insert", 10**9), ("select", 1), ("select", 2)],
        [("insert", 7), ("insert", 7), ("rank", 8)],
        [("insert", 7), ("delete", 7), ("delete", 7), ("rank", 8)],
        [("insert", 3), ("insert", 1), ("insert", 2), ("select", 3)],
        [("insert", 5), ("insert", 1), ("range_min", 1, 5), ("range_min", 6, 10)],
        [("insert", 5), ("insert", 5), ("select", 1), ("rank", 5)],
        [("insert", -5), ("insert", 5), ("range_min", -5, 5)],
        [("insert", 2), ("insert", 4), ("insert", 6), ("rank", 5)],
        [("insert", 2), ("insert", 4), ("insert", 6), ("select", 2), ("select", 3)],
        [("insert", 1), ("insert", 2), ("insert", 3), ("delete", 2), ("select", 2)],
        [("insert", 1), ("insert", 2), ("insert", 3), ("delete", 2), ("rank", 2)],
        [("insert", 10), ("insert", 20), ("insert", 30), ("range_min", 20, 20)],
        [("insert", 10), ("insert", 20), ("insert", 30), ("range_min", 10, 30)],
        [("insert", 10), ("insert", 20), ("insert", 30), ("range_min", 11, 29)],
        [("insert", 4), ("insert", 4), ("insert", 1), ("select", 1), ("select", 2)],
    ]
    for _ in range(12):
        n = rng.randint(1, 8)
        ops = []
        for _ in range(n):
            v = rng.randint(-5, 5)
            r = rng.random()
            if r < 0.35:
                ops.append(("insert", v))
            elif r < 0.50:
                ops.append(("delete", v))
            elif r < 0.70:
                ops.append(("rank", v))
            elif r < 0.85:
                ops.append(("select", rng.randint(1, 4)))
            else:
                lo = rng.randint(-5, 5)
                hi = lo + rng.randint(0, 3)
                ops.append(("range_min", lo, hi))
        cases.append(ops)
    return [(ops,) for ops in cases]


def gen_large(rng):
    cases = []
    for case in range(3):
        n = 150000
        ops = []
        for _ in range(n):
            r = rng.random()
            if case == 0:
                if r < 0.30:
                    ops.append(("insert", rng.randint(-1000, 1000)))
                elif r < 0.45:
                    ops.append(("delete", rng.randint(-1000, 1000)))
                elif r < 0.65:
                    ops.append(("rank", rng.randint(-1000, 1000)))
                elif r < 0.80:
                    ops.append(("select", rng.randint(1, 5000)))
                else:
                    lo = rng.randint(-1000, 1000)
                    hi = lo + rng.randint(0, 200)
                    ops.append(("range_min", lo, hi))
            elif case == 1:
                if r < 0.55:
                    ops.append(("insert", rng.randint(-10**9, 10**9)))
                elif r < 0.75:
                    ops.append(("rank", rng.randint(-10**9, 10**9)))
                else:
                    ops.append(("select", rng.randint(1, 150000)))
            else:
                if r < 0.25:
                    ops.append(("insert", rng.randint(-100, 100)))
                elif r < 0.40:
                    ops.append(("delete", rng.randint(-100, 100)))
                elif r < 0.60:
                    lo = rng.randint(-100, 50)
                    hi = lo + rng.randint(0, 100)
                    ops.append(("range_min", lo, hi))
                elif r < 0.80:
                    ops.append(("rank", rng.randint(-100, 100)))
                else:
                    ops.append(("select", rng.randint(1, 101)))
        cases.append(ops)
    return [(ops,) for ops in cases]
