import random

SPEC = '''
offline_domination_interval_counting(intervals, probes)

You are given two lists of weighted intervals.

- intervals: a list of N tuples (l, r, w), where l and r are integers with -10^9 <= l <= r <= 10^9 and w is a positive integer weight, 1 <= w <= 10^9.
- probes: a list of M tuples (p, q, v), where p and q are integers with -10^9 <= p <= q <= 10^9 and v is a positive integer probe weight, 1 <= v <= 10^9.

An interval i = (l_i, r_i, w_i) dominates a probe j = (p_j, q_j, v_j) if and only if:

1. left ordering: l_i <= p_j; and
2. weight bound: w_i <= v_j.

The right endpoints r_i and q_j do not affect domination. Ties count as domination: l_i == p_j and w_i == v_j still counts.

Return a list of M integers, where the j-th integer is the number of intervals in `intervals` that dominate `probes[j]`.

Limits: 0 <= N, M <= 30000. All coordinates are integers in [-10^9, 10^9]. All weights are positive integers in [1, 10^9]. The solution must handle the largest sizes in about a second.

Worked example:

intervals = [(1, 10, 5), (2, 20, 3), (1, 5, 7)]
probes = [(3, 100, 4), (1, 50, 5)]

For probe (3, 100, 4): only (2, 20, 3) has l <= 3 and w <= 4, so the count is 1.
For probe (1, 50, 5): only (1, 10, 5) has l <= 1 and w <= 5, so the count is 1.

Return [1, 1].
'''

ENTRY = "offline_domination_interval_counting"

def brute(intervals, probes):
    ans = []
    for p, q, v in probes:
        cnt = 0
        for l, r, w in intervals:
            if l <= p and w <= v:
                cnt += 1
        ans.append(cnt)
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 10, 5)]),
        ([(1, 2, 3)], []),
        ([(1, 2, 3)], [(1, 2, 3)]),
        ([(1, 2, 3)], [(1, 2, 2)]),
        ([(1, 2, 3)], [(1, 2, 4)]),
        ([(5, 9, 1), (5, 8, 2), (5, 7, 3)], [(5, 100, 2)]),
        ([(0, 10, 10), (0, 20, 20), (0, 30, 30)], [(0, 1, 20)]),
        ([(-5, 5, 1), (-5, 6, 2), (-5, 7, 3)], [(-5, 100, 2)]),
        ([(-10, 10, 100)], [(-10, 20, 100)]),
        ([(-10, 10, 100)], [(-11, 20, 100)]),
        ([(-10, 10, 100)], [(-10, 20, 99)]),
        ([(0, 100, 1), (0, 100, 1), (0, 100, 1)], [(0, 1, 1)]),
        ([(0, 100, 1), (0, 100, 2), (0, 100, 3)], [(0, 1, 2)]),
        ([(1, 2, 5), (2, 3, 5), (3, 4, 5)], [(2, 9, 5)]),
        ([(1, 2, 5), (2, 3, 5), (3, 4, 5)], [(1, 9, 5)]),
        ([(1, 2, 5), (2, 3, 5), (3, 4, 5)], [(3, 9, 5)]),
        ([(1, 2, 1), (2, 3, 2), (3, 4, 3)], [(2, 9, 2)]),
        ([(1, 2, 3), (2, 3, 2), (3, 4, 1)], [(2, 9, 2)]),
        ([(1, 2, 2), (2, 3, 2), (3, 4, 2)], [(2, 9, 1)]),
        ([(1, 2, 2), (2, 3, 2), (3, 4, 2)], [(2, 9, 2)]),
        ([(1, 2, 2), (2, 3, 2), (3, 4, 2)], [(2, 9, 3)]),
        ([(-100, 100, 50), (-50, 50, 50), (0, 10, 50)], [(-25, 1000, 50)]),
        ([(-100, 100, 50), (-50, 50, 50), (0, 10, 50)], [(-75, 1000, 49)]),
        ([(-100, 100, 50), (-50, 50, 50), (0, 10, 50)], [(-75, 1000, 50)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(-3, 3)
            r = l + rng.randint(0, 4)
            w = rng.randint(1, 4)
            intervals.append((l, r, w))
        probes = []
        for _ in range(m):
            p = rng.randint(-3, 3)
            q = p + rng.randint(0, 4)
            v = rng.randint(1, 4)
            probes.append((p, q, v))
        cases.append((intervals, probes))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        m = 30000
        intervals = []
        for _ in range(n):
            l = rng.randint(-10**9, 10**9 - 1000000)
            r = l + rng.randint(0, 1000000)
            w = rng.randint(1, 10**9)
            intervals.append((l, r, w))
        probes = []
        for _ in range(m):
            p = rng.randint(-10**9, 10**9 - 1000000)
            q = p + rng.randint(0, 1000000)
            v = rng.randint(1, 10**9)
            probes.append((p, q, v))
        cases.append((intervals, probes))
    return cases
