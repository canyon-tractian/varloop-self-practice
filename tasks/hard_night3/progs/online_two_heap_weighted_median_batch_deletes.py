SPEC = '''
online_two_heap_weighted_median_batch_deletes(ops)

ops is a list of operations. Each operation is a tuple:
- ("insert", x, w): add nonnegative integer weight w at integer value x.
- ("delete", x, w): remove nonnegative integer weight w at integer value x. Inputs are valid: w never exceeds the current weight at x. A delete with w == 0 removes no weight and cannot remove positive-weight items; it leaves all items at x unchanged.
- ("median",): query the weighted median of the current multiset.

Return a list containing one result for every ("median",) operation, in the order the queries appear. Non-median operations produce no output.

Weighted median: let the distinct values be v_1 < ... < v_k with current weights w_i, prefix sums P_i = w_1 + ... + w_i, and total W = sum_i w_i. The median is the smallest v_i such that P_i >= W / 2. Equivalently, use integer comparison 2*P_i >= W. If W == 0, including when only zero-weight items exist, the median result is None. Exact ties are resolved by choosing the lower value: if the half-weight boundary falls exactly at a value, that value is returned.

Limits: up to 120,000 operations per test, up to 30,000 median queries, integer values with absolute value at most 10^9, weights at most 10^9, and total weight at most 10^18. The solution must handle the largest allowed inputs in about a second.

Worked example:
ops = [("insert", 1, 1), ("insert", 2, 1), ("median",), ("delete", 1, 1), ("median",)]
returns [1, 2]
because initially W = 2 and the first value reaches half the weight, so the median is 1; after deleting value 1, only value 2 remains.
'''

ENTRY = "online_two_heap_weighted_median_batch_deletes"

def brute(ops):
    weights = {}
    out = []
    for op in ops:
        kind = op[0]
        if kind == "insert":
            _, x, w = op
            weights[x] = weights.get(x, 0) + w
        elif kind == "delete":
            _, x, w = op
            if w == 0:
                continue
            cur = weights.get(x, 0)
            if w > cur:
                raise ValueError("delete exceeds available weight")
            cur -= w
            if cur == 0:
                weights.pop(x, None)
            else:
                weights[x] = cur
        elif kind == "median":
            total = sum(weights.values())
            if total == 0:
                out.append(None)
                continue
            pref = 0
            med = None
            for v in sorted(weights):
                pref += weights[v]
                if 2 * pref >= total:
                    med = v
                    break
            out.append(med)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        ([],),
        ([("insert", 5, 1), ("median",)],),
        ([("insert", 1, 1), ("insert", 2, 1), ("median",)],),
        ([("insert", 1, 2), ("insert", 2, 2), ("median",)],),
        ([("insert", 1, 1), ("insert", 2, 2), ("insert", 3, 1), ("median",)],),
        ([("insert", 1, 1), ("insert", 2, 1), ("insert", 3, 1), ("insert", 4, 1), ("median",)],),
        ([("insert", 1, 1), ("insert", 2, 1), ("insert", 3, 2), ("median",)],),
        ([("insert", 7, 0), ("delete", 7, 0), ("median",)],),
        ([("insert", 9, 3), ("delete", 9, 0), ("median",)],),
        ([("insert", 4, 2), ("delete", 4, 2), ("median",)],),
        ([("insert", 4, 5), ("delete", 4, 2), ("median",)],),
        ([("insert", 1, 1), ("insert", 1, 2), ("median",)],),
        ([("insert", -3, 2), ("insert", 0, 1), ("insert", 4, 2), ("median",)],),
        ([("insert", 2, 1), ("delete", 2, 1), ("insert", 2, 3), ("median",)],),
        ([("insert", 1, 5), ("insert", 2, 5), ("delete", 1, 5), ("median",)],),
    ]
    for _ in range(40):
        ops = []
        weights = {}
        for _ in range(rng.randint(0, 12)):
            r = rng.random()
            if r < 0.55:
                x = rng.randint(-5, 5)
                w = rng.choice([0, 1, 1, 2, 3])
                ops.append(("insert", x, w))
                weights[x] = weights.get(x, 0) + w
            elif r < 0.8:
                positive = [x for x, w in weights.items() if w > 0]
                if not positive:
                    ops.append(("median",))
                    continue
                x = rng.choice(positive)
                w = rng.randint(0, weights[x])
                ops.append(("delete", x, w))
                weights[x] -= w
                if weights[x] == 0:
                    del weights[x]
            else:
                ops.append(("median",))
        cases.append((ops,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        weights = {}
        for _ in range(80000):
            x = rng.randint(0, 1000)
            w = rng.randint(1, 10)
            ops.append(("insert", x, w))
            weights[x] = weights.get(x, 0) + w
        for _ in range(20000):
            positive = [x for x, w in weights.items() if w > 0]
            if not positive:
                break
            x = rng.choice(positive)
            w = rng.randint(0, weights[x])
            ops.append(("delete", x, w))
            weights[x] -= w
            if weights[x] == 0:
                del weights[x]
        for _ in range(20000):
            ops.append(("median",))
        cases.append((ops,))
    return cases
