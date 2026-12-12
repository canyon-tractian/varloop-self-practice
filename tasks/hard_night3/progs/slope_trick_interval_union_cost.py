import math
from fractions import Fraction

SPEC = '''
slope_trick_interval_union_cost(intervals)

Input:
  intervals is a list of tuples (l, r, lw, rw), where:
    1 <= l < r <= 10^9
    0 <= lw, rw <= 10^9
  Intervals overlap when l_i <= r_j and l_j <= r_i.
  Build connected components of the overlap graph.

For each component, choose one integer k.
Slope constraints for interval (l, r, lw, rw):
  lw <= k * l   and   k * r <= rw
equivalently:
  k >= lw / l   and   k <= rw / r

Cost of interval (l, r, lw, rw) for integer k:
  abs(lw - k * l) + abs(rw - k * r)

For each component, choose the integer k satisfying all slope constraints
in that component that minimizes the sum of interval costs.
Return the sum of component costs.
Return -1 if some component has no integer k satisfying its constraints.
Return 0 for an empty input.

Input limits:
  n = len(intervals) up to 200000
  l, r up to 10^9
  lw, rw up to 10^9
  k may range up to about 5 * 10^8
  A solution must handle the largest inputs in about one second.

Worked example:
  intervals = [(1, 2, 0, 10)]
  constraints give 0 <= k <= 5.
  cost(k) = abs(0 - k*1) + abs(10 - k*2) = k + abs(10 - 2*k).
  The minimum over integer k in [0, 5] is at k = 5 and equals 5.
  Return 5.
'''

ENTRY = "slope_trick_interval_union_cost"


def brute(intervals):
    if not intervals:
        return 0

    n = len(intervals)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i in range(n):
        li, ri, _, _ = intervals[i]
        for j in range(i + 1, n):
            lj, rj, _, _ = intervals[j]
            if li <= rj and lj <= ri:
                union(i, j)

    groups = {}
    for i, interval in enumerate(intervals):
        groups.setdefault(find(i), []).append(interval)

    total = 0
    for group in groups.values():
        lower = Fraction(0, 1)
        upper = None
        for l, r, lw, rw in group:
            lower = max(lower, Fraction(lw, l))
            cand = Fraction(rw, r)
            upper = cand if upper is None else min(upper, cand)

        if lower > upper:
            return -1

        k_min = math.ceil(lower)
        k_max = math.floor(upper)
        if k_min > k_max:
            return -1

        best = None
        for k in range(k_min, k_max + 1):
            cost = 0
            for l, r, lw, rw in group:
                cost += abs(lw - k * l) + abs(rw - k * r)
            if best is None or cost < best:
                best = cost
        total += best

    return total


def gen_small(rng):
    cases = [
        [],
        [(1, 2, 0, 0)],
        [(1, 2, 0, 10)],
        [(1, 2, 5, 5)],
        [(1, 2, 2, 4)],
        [(1, 3, 0, 6)],
        [(2, 4, 4, 8)],
        [(1, 2, 1, 3), (2, 3, 1, 3)],
        [(1, 2, 0, 10), (3, 4, 0, 10)],
        [(1, 4, 0, 8), (2, 3, 0, 6)],
        [(1, 2, 0, 1), (1, 2, 0, 1)],
        [(1, 2, 0, 2), (1, 2, 0, 4)],
        [(1, 2, 3, 3), (1, 2, 0, 10)],
        [(1, 2, 0, 1), (1, 2, 0, 2)],
        [(1, 2, 0, 2), (1, 2, 0, 2)],
        [(1, 2, 0, 3), (1, 2, 0, 3)],
        [(1, 2, 0, 4), (1, 2, 0, 4)],
        [(1, 2, 0, 5), (1, 2, 0, 5)],
        [(1, 2, 0, 6), (1, 2, 0, 6)],
        [(1, 2, 0, 7), (1, 2, 0, 7)],
        [(1, 2, 0, 8), (1, 2, 0, 8)],
        [(1, 2, 0, 9), (1, 2, 0, 9)],
        [(1, 2, 0, 10), (1, 2, 0, 10)],
        [(1, 2, 0, 11), (1, 2, 0, 11)],
        [(1, 2, 0, 12), (1, 2, 0, 12)],
    ]

    while len(cases) < 30:
        n = rng.randint(0, 4)
        case = []
        for _ in range(n):
            l = rng.randint(1, 3)
            r = rng.randint(l + 1, 4)
            lw = rng.randint(0, 4)
            rw = rng.randint(0, 4)
            case.append((l, r, lw, rw))
        cases.append(case)

    return [(case,) for case in cases]


def gen_large(rng):
    n = 200000
    case1 = [(1, 2, 0, 10 ** 9) for _ in range(n)]
    case2 = [(2 * i + 1, 2 * i + 2, 0, 10 ** 9) for i in range(n)]
    case3 = [(1, i + 2, 0, 10 ** 9) for i in range(n)]
    return [(case1,), (case2,), (case3,)]
