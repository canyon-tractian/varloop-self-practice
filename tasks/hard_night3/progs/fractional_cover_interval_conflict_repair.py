SPEC = '''
fractional_cover_interval_conflict_repair(intervals, required_points)

You are given intervals and required integer points. Each interval is a tuple
(left, right, cost, left_label, right_label, repair_cost), where left <= right,
cost and repair_cost are nonnegative integers, and left_label and right_label are
nonnegative integers.

Choose a subset of intervals so that every required point is covered by at least
one chosen interval. If a chosen interval has left_label xor right_label != 0,
it is a conflict and its repair_cost is added. The fractional interval cover cost
of a chosen interval is cost * (right - left + 1), plus repair_cost when the
interval conflicts.

Return a tuple (cost, chosen), where chosen is the list of chosen interval
indices in increasing order. If no subset covers all required points, return
(None, []). Among all optimal solutions, return the lexicographically smallest
chosen list.

Input limits: at most 2000 intervals, at most 2000 required points, coordinates
from 0 to 10^9, labels from 0 to 2^64 - 1. The solution must handle the largest
sizes in about a second.

Worked example:
intervals = [(0, 2, 2, 1, 0, 7), (3, 5, 1, 0, 0, 0)]
required_points = [0, 1, 2, 3, 4, 5]
The first interval covers 0..2 with cost 2*3 + 7 = 13 because 1 xor 0 != 0.
The second covers 3..5 with cost 1*3 = 3.
Return (16, [0, 1]).
'''

ENTRY = "fractional_cover_interval_conflict_repair"

def brute(intervals, required_points):
    n = len(intervals)
    best = None
    for mask in range(1, 1 << n):
        chosen = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for p in required_points:
            if not any(intervals[i][0] <= p <= intervals[i][1] for i in chosen):
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for i in chosen:
            l, r, cost_i, a, b, repair_i = intervals[i]
            cost += cost_i * (r - l + 1)
            if (a ^ b) != 0:
                cost += repair_i
        cand = (cost, chosen)
        if best is None or cand < best:
            best = cand
    if best is None:
        return (None, [])
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([], [0]),
        ([(0, 0, 5, 1, 1, 3)], [0]),
        ([(0, 2, 2, 1, 0, 7)], [0, 1, 2]),
        ([(0, 1, 1, 0, 0, 0), (0, 1, 1, 0, 0, 0)], [0, 1]),
        ([(0, 1, 1, 0, 0, 0), (2, 3, 1, 0, 0, 0)], [0, 1, 2, 3]),
        ([(0, 0, 1, 2 ** 40, 1, 5)], [0]),
        ([(0, 1, 1, 0, 0, 0)], [0, 2]),
        ([(0, 1, 1, 0, 0, 0), (1, 2, 1, 0, 0, 0)], [0, 1, 2]),
        ([(0, 2, 0, 0, 0, 0)], [0, 1, 2]),
        ([(0, 0, 1, 0, 0, 0), (0, 0, 2, 0, 0, 0)], [0]),
        ([(0, 3, 2, 3, 1, 4)], [0, 1, 2, 3]),
    ]
    for _ in range(35):
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 3)
            r = l + rng.randint(0, 2)
            cost = rng.randint(0, 3)
            a = rng.randint(0, 3)
            b = rng.randint(0, 3)
            repair = rng.randint(0, 3)
            intervals.append((l, r, cost, a, b, repair))
        m = rng.randint(0, 4)
        required = sorted(rng.sample(range(0, 6), m))
        cases.append((intervals, required))
    return cases

def gen_large(rng):
    n = 1500
    req = list(range(n))
    intervals = []
    for i in range(n - 1):
        intervals.append((i, i + 1, 1, 0, 0, 0))
    intervals.append((n - 1, n - 1, 1, 0, 0, 0))
    case1 = (intervals, req)

    req = list(range(n))
    intervals = []
    for i in range(n - 1):
        intervals.append((i, i + 1, 1, 1, 0, 2))
    intervals.append((n - 1, n - 1, 1, 0, 0, 0))
    case2 = (intervals, req)

    req = list(range(0, 2 * n, 2))
    intervals = []
    for k in range(n):
        l = 2 * k
        r = 2 * k + 1
        a = k & 1
        b = (k + 1) & 1
        intervals.append((l, r, 1, a, b, 1))
    case3 = (intervals, req)

    return [case1, case2, case3]
