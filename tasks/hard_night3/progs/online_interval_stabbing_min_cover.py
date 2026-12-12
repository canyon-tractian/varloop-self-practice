import random

SPEC = '''
online_interval_stabbing_min_cover(operations)

operations is a list of tuples, one per insertion. Each tuple is
("insert", l, r, w), where l and r are integers with 0 <= l <= r <= 10**9
and w is an integer with 1 <= w <= 10**9.

After every insertion, compute the minimum cost of a stabbing set for the
current family of inserted intervals.

A stabbing set is a nonempty set of integer points chosen from the set of
endpoints of the inserted intervals. A point p stabs an interval [a, b]
when a <= p <= b. The cost of a point p is the sum of the weights of all
inserted intervals containing p. The cost of a stabbing set is the sum of
the costs of its chosen points. A stabbing set must stab every inserted
interval.

Return a list of integers, one answer per insertion, in insertion order.
Each answer is the minimum possible cost after that insertion.

Input size limits: operations length up to 1500; l, r up to 10**9; w up to
10**9. The solution must handle the largest tests in about one second.

Worked example:
operations = [("insert", 0, 10, 5), ("insert", 2, 8, 3)]
After the first insertion the answer is 5. After the second insertion,
choosing point 2 or point 8 stabs both intervals and costs 5 + 3 = 8,
which is minimal. Return [5, 8].
'''

ENTRY = "online_interval_stabbing_min_cover"


def brute(operations):
    intervals = []
    answers = []
    for op in operations:
        if op[0] != "insert":
            raise ValueError("unknown operation")
        _, l, r, w = op
        intervals.append((l, r, w))

        points = sorted({p for iv in intervals for p in (iv[0], iv[1])})
        best = None
        for mask in range(1, 1 << len(points)):
            chosen = [points[i] for i in range(len(points)) if (mask >> i) & 1]
            if not all(any(l <= p <= r for p in chosen) for l, r, _ in intervals):
                continue
            cost = 0
            for p in chosen:
                cost += sum(w for l, r, w in intervals if l <= p <= r)
            if best is None or cost < best:
                best = cost
        answers.append(best)
    return answers


def gen_small(rng):
    cases = [
        [],
        [("insert", 0, 0, 1)],
        [("insert", 0, 10, 5)],
        [("insert", 0, 10, 5), ("insert", 0, 10, 7)],
        [("insert", 0, 5, 1), ("insert", 10, 15, 1)],
        [("insert", 0, 10, 1), ("insert", 2, 8, 1)],
        [("insert", 0, 10, 5), ("insert", 2, 8, 3)],
        [("insert", 0, 10, 1), ("insert", 5, 15, 1)],
        [("insert", 0, 10, 1), ("insert", 0, 10, 1), ("insert", 0, 10, 1)],
        [("insert", 0, 10, 1), ("insert", 0, 10, 2), ("insert", 0, 10, 3)],
        [("insert", 0, 10, 1), ("insert", 5, 5, 4)],
        [("insert", 0, 10, 1), ("insert", 0, 10, 1), ("insert", 0, 10, 1), ("insert", 0, 10, 1)],
        [("insert", 10**9, 10**9, 10**9)],
        [("insert", 0, 10**9, 10**9), ("insert", 0, 10**9, 1)],
    ]
    for _ in range(20):
        n = rng.randint(1, 5)
        ops = []
        for _ in range(n):
            l = rng.randint(0, 4)
            r = rng.randint(l, 4)
            w = rng.randint(1, 3)
            ops.append(("insert", l, r, w))
        cases.append(ops)
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(1500):
            l = 0
            r = rng.randint(1, 10**9)
            w = rng.randint(1, 10**9)
            ops.append(("insert", l, r, w))
        cases.append(ops)
    return cases
