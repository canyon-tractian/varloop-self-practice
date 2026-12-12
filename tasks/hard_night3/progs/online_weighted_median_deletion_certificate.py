SPEC = '''
online_weighted_median_deletion_certificate(operations, delta)

operations is a list of operation tuples (op, value, weight), where op is "insert" or "delete". Insert adds weight to value; delete removes weight from value. Values are integers, weights are positive integers, and deletes are always valid. delta is a nonnegative float.

After every operation, maintain a certificate for the current weighted median. The weighted median of a nonempty multiset is the smallest value v such that the total weight of items with value <= v is at least half the total weight. The certificate is an interval [lo, hi] containing that median with hi - lo <= delta. Return a list with one dictionary per operation, in operation order: {"lo": ..., "hi": ..., "width": ..., "ok": ...}. For an empty multiset return {"lo": None, "hi": None, "width": None, "ok": True}. For a nonempty multiset, lo and hi are floats, width is hi - lo, and ok is True exactly when width <= delta and the interval contains the weighted median.

Limits: len(operations) <= 20000; |value| <= 10^9; 1 <= weight <= 10^6; 0 <= delta <= 10^6. A correct solution must handle the largest cases in about a second.

Worked example: operations = [("insert", 1, 2), ("insert", 2, 2), ("delete", 1, 1)], delta = 0.0.
After insert 1: total weight 2, median 1 -> {"lo": 1.0, "hi": 1.0, "width": 0.0, "ok": True}.
After insert 2: total weight 4, cumulative weight through 1 is 2 >= 2, median 1 -> {"lo": 1.0, "hi": 1.0, "width": 0.0, "ok": True}.
After delete 1 weight 1: counts are {1: 1, 2: 2}, total weight 3, half is 1.5; cumulative through 1 is 1 < 1.5 and cumulative through 2 is 3 >= 1.5, so median 2 -> {"lo": 2.0, "hi": 2.0, "width": 0.0, "ok": True}.
Return [{"lo": 1.0, "hi": 1.0, "width": 0.0, "ok": True}, {"lo": 1.0, "hi": 1.0, "width": 0.0, "ok": True}, {"lo": 2.0, "hi": 2.0, "width": 0.0, "ok": True}].
'''

ENTRY = "online_weighted_median_deletion_certificate"

def brute(operations, delta):
    counts = {}
    out = []
    for op in operations:
        kind, value, weight = op
        if kind == "insert":
            counts[value] = counts.get(value, 0) + weight
        elif kind == "delete":
            counts[value] = counts.get(value, 0) - weight
            if counts[value] == 0:
                del counts[value]
        else:
            raise ValueError("bad operation")
        total = sum(counts.values())
        if total == 0:
            out.append({"lo": None, "hi": None, "width": None, "ok": True})
            continue
        half = total / 2
        cum = 0
        median = None
        for v in sorted(counts):
            cum += counts[v]
            if cum >= half:
                median = v
                break
        width = 0.0
        out.append({"lo": float(median), "hi": float(median), "width": width, "ok": width <= delta})
    return out

def gen_small(rng):
    tuples = [
        ([], 1.0),
        ([], 0.0),
        ([("insert", 5, 3)], 0.0),
        ([("insert", 5, 3), ("delete", 5, 3)], 1.0),
        ([("insert", 5, 3), ("delete", 5, 2)], 0.0),
        ([("insert", 1, 1), ("insert", 2, 1)], 0.0),
        ([("insert", 1, 2), ("insert", 2, 2)], 0.0),
        ([("insert", 7, 2), ("insert", 7, 3)], 0.0),
        ([("insert", -10**9, 1), ("insert", 10**9, 1)], 0.0),
        ([("insert", 0, 10)], 100.0),
        ([("insert", 4, 1), ("insert", 4, 1), ("insert", 8, 1)], 0.0),
        ([("insert", 3, 5), ("delete", 3, 5), ("insert", 9, 2)], 0.5),
        ([("insert", 2, 1), ("insert", 2, 1), ("insert", 2, 1)], 0.0),
        ([("insert", 6, 4), ("delete", 6, 1), ("insert", 6, 2)], 0.0),
        ([("insert", -5, 2), ("insert", 5, 2), ("insert", 0, 1)], 0.0),
        ([("insert", 10, 1), ("insert", 20, 1), ("insert", 30, 1)], 0.0),
        ([("insert", 1, 1), ("insert", 2, 1), ("insert", 3, 1), ("insert", 4, 1)], 0.0),
        ([("insert", 100, 1), ("delete", 100, 1)], 0.0),
        ([("insert", 8, 3), ("insert", 8, 1)], 0.0),
        ([("insert", 1, 1), ("insert", 2, 1), ("insert", 3, 1)], 2.0),
    ]
    for _ in range(20):
        ops = []
        counts = {}
        for _ in range(rng.randint(0, 8)):
            if not counts or rng.random() < 0.65:
                v = rng.choice([-3, 0, 1, 2, 5, 10])
                w = rng.randint(1, 5)
                ops.append(("insert", v, w))
                counts[v] = counts.get(v, 0) + w
            else:
                v = rng.choice(list(counts))
                w = rng.randint(1, counts[v])
                ops.append(("delete", v, w))
                counts[v] -= w
                if counts[v] == 0:
                    del counts[v]
        tuples.append((ops, rng.choice([0.0, 0.5, 1.0, 10.0])))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        ops = []
        counts = {}
        for _ in range(20000):
            if not counts or rng.random() < 0.6:
                v = rng.randint(-10**6, 10**6)
                w = rng.randint(1, 100)
                ops.append(("insert", v, w))
                counts[v] = counts.get(v, 0) + w
            else:
                v = rng.choice(list(counts))
                w = rng.randint(1, counts[v])
                ops.append(("delete", v, w))
                counts[v] -= w
                if counts[v] == 0:
                    del counts[v]
        tuples.append((ops, rng.choice([0.5, 1.0, 2.0])))
    return tuples
