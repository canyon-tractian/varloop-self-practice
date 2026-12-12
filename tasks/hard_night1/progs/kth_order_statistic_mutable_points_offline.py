import random

SPEC = '''
kth_order_statistic_mutable_points_offline(n, operations)

You are given an integer n (1 <= n <= 200000), the size of a value universe: values are integers 1 through n. You are given a list operations of length m (0 <= m <= 200000). The multiset starts empty.

Each operation is a tuple:
- ("point", v): query how many items currently have value v. v is an integer in [1, n].
- ("update", v, delta): change the number of items at value v by delta. delta is a nonzero integer with abs(delta) <= 1000, and the resulting count at v must remain nonnegative.
- ("kth", k): query the kth smallest value in the current multiset, 1-based. k is an integer. If k < 1 or the multiset has fewer than k items, the answer is None; otherwise return the value v that is kth in ascending order.

Return a list containing the answers to all "point" and "kth" operations, in the order they appear. "update" operations produce no output.

Rules:
- Values are integers 1 through n.
- Counts are nonnegative integers.
- Updates may increase or decrease a count, but never make it negative.
- The solution must handle n <= 200000 and m <= 200000 in about one second.

Worked example:
kth_order_statistic_mutable_points_offline(5, [("update", 3, 2), ("update", 1, 1), ("kth", 1), ("point", 3), ("update", 3, -1), ("kth", 3), ("kth", 4)])
returns [1, 2, None, None].
'''

ENTRY = "kth_order_statistic_mutable_points_offline"

def brute(n, operations):
    counts = [0] * (n + 1)
    total = 0
    out = []
    for op in operations:
        kind = op[0]
        if kind == "point":
            _, v = op
            out.append(counts[v])
        elif kind == "update":
            _, v, delta = op
            counts[v] += delta
            total += delta
        elif kind == "kth":
            _, k = op
            if not isinstance(k, int) or isinstance(k, bool):
                out.append(None)
                continue
            if k < 1 or k > total:
                out.append(None)
                continue
            seen = 0
            answer = None
            for v in range(1, n + 1):
                c = counts[v]
                if c:
                    if seen + c >= k:
                        answer = v
                        break
                    seen += c
            out.append(answer)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    return [
        (1, []),
        (1, [("point", 1)]),
        (1, [("update", 1, 5), ("point", 1), ("kth", 1), ("kth", 5), ("kth", 6)]),
        (2, [("update", 1, 1), ("update", 2, 1), ("kth", 1), ("kth", 2), ("kth", 3)]),
        (3, [("update", 2, 3), ("kth", 1), ("kth", 3), ("kth", 4)]),
        (3, [("update", 1, 2), ("update", 3, 2), ("kth", 2), ("kth", 3), ("kth", 4)]),
        (4, [("update", 2, 1), ("update", 2, 1), ("update", 4, 1), ("point", 2), ("kth", 3), ("kth", 4)]),
        (5, [("update", 5, 2), ("update", 1, 2), ("update", 3, 1), ("kth", 1), ("kth", 2), ("kth", 3), ("kth", 4), ("kth", 5)]),
        (2, [("update", 1, 3), ("update", 1, -2), ("point", 1), ("kth", 1), ("kth", 2)]),
        (2, [("update", 2, 2), ("update", 2, -2), ("point", 2), ("kth", 1)]),
        (3, [("update", 1, 1), ("update", 2, 1), ("update", 3, 1), ("update", 2, -1), ("kth", 1), ("kth", 2), ("kth", 3)]),
        (1, [("update", 1, 1), ("update", 1, 1), ("kth", 2), ("point", 1)]),
        (4, [("kth", 1), ("point", 4)]),
        (4, [("update", 4, 1), ("update", 1, 1), ("kth", 1), ("kth", 2)]),
        (5, [("update", 2, 1), ("update", 4, 1), ("update", 2, 1), ("kth", 2), ("kth", 3), ("kth", 4)]),
        (3, [("update", 1, 1), ("update", 1, 1), ("update", 2, 1), ("kth", 2), ("kth", 3), ("kth", 4)]),
        (6, [("update", 6, 1), ("update", 1, 1), ("update", 6, 1), ("kth", 2), ("kth", 3), ("kth", 4)]),
        (2, [("update", 1, 2), ("update", 2, 2), ("kth", 2), ("kth", 3), ("kth", 4)]),
        (3, [("update", 2, 2), ("update", 1, 1), ("update", 3, 1), ("kth", 2), ("kth", 3), ("kth", 4), ("kth", 5)]),
        (5, [("update", 1, 1), ("update", 5, 1), ("update", 3, 1), ("update", 3, 1), ("kth", 2), ("kth", 3), ("kth", 4), ("kth", 5)]),
        (2, [("update", 1, 1), ("update", 2, 1), ("update", 1, -1), ("kth", 1), ("kth", 2)]),
        (3, [("update", 1, 1), ("update", 2, 1), ("update", 3, 1), ("update", 1, -1), ("update", 3, -1), ("kth", 1), ("kth", 2)]),
        (4, [("update", 2, 1), ("update", 2, 1), ("update", 2, 1), ("kth", 3), ("kth", 4)]),
        (2, [("update", 1, 1), ("update", 2, 1), ("point", 1), ("point", 2)]),
        (3, [("update", 1, 1), ("update", 2, 1), ("update", 3, 1), ("point", 1), ("point", 2), ("point", 3)]),
        (2, [("update", 1, 1), ("update", 2, 1), ("kth", 1), ("kth", 2), ("kth", 3)]),
        (5, [("update", 5, 1), ("update", 1, 1), ("update", 5, 1), ("update", 1, 1), ("kth", 1), ("kth", 2), ("kth", 3), ("kth", 4)]),
        (1, [("update", 1, 1), ("update", 1, 1), ("update", 1, 1), ("kth", 3), ("kth", 4)]),
        (3, [("update", 1, 2), ("update", 2, 2), ("update", 3, 2), ("kth", 4), ("kth", 5), ("kth", 6)]),
        (4, [("update", 4, 1), ("update", 2, 1), ("update", 4, 1), ("update", 2, 1), ("kth", 1), ("kth", 2), ("kth", 3), ("kth", 4)]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 200000
        counts = [0] * (n + 1)
        total = 0
        ops = []
        for _ in range(m):
            r = rng.random()
            if r < 0.35:
                v = rng.randint(1, n)
                ops.append(("point", v))
            elif r < 0.75:
                v = rng.randint(1, n)
                if counts[v] == 0:
                    delta = rng.randint(1, 1000)
                elif rng.random() < 0.5:
                    delta = rng.randint(1, 1000)
                else:
                    delta = -rng.randint(1, min(1000, counts[v]))
                counts[v] += delta
                total += delta
                ops.append(("update", v, delta))
            else:
                if total == 0:
                    k = rng.randint(1, 2)
                else:
                    k = rng.randint(1, total + 5)
                ops.append(("kth", k))
        cases.append((n, ops))
    return cases
