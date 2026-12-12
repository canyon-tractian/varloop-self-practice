SPEC = '''
Given a list `intervals` of `n` closed intervals, where each interval is `[left, right, weight]` (integers, `left <= right`, `weight >= 1`), find the minimum total weight of a subset `S` of interval indices such that every interval intersects at least one interval in `S`. Two closed intervals `[l1, r1]` and `[l2, r2]` intersect iff `max(l1, l2) <= min(r1, r2)`; an interval intersects itself. Return the minimum total weight of such an `S` (`0` for empty input). For nonempty input a solution always exists because choosing all intervals works.

Function signature: `interval_stabbing_min_hitting_weight(intervals)`.

Input size limits: `0 <= n <= 300`; `-10**9 <= left <= right <= 10**9`; `1 <= weight <= 10**6`. The solution must handle the largest sizes in about one second.

Worked example: `intervals = [[0, 10, 5], [5, 15, 3], [20, 30, 7]]`. The minimum is `10`: choose interval `1` (weight `3`) to stab interval `0`, and interval `2` (weight `7`) to stab interval `2`; the total weight is `3 + 7 = 10`.
'''

ENTRY = "interval_stabbing_min_hitting_weight"

def brute(intervals):
    n = len(intervals)
    if n == 0:
        return 0
    best = None
    for mask in range(1, 1 << n):
        ok = True
        for i in range(n):
            li, ri, _ = intervals[i]
            hit = False
            for j in range(n):
                if not ((mask >> j) & 1):
                    continue
                lj, rj, _ = intervals[j]
                if max(li, lj) <= min(ri, rj):
                    hit = True
                    break
            if not hit:
                ok = False
                break
        if ok:
            weight = sum(intervals[j][2] for j in range(n) if ((mask >> j) & 1))
            if best is None or weight < best:
                best = weight
    return best

def gen_small(rng):
    cases = [
        [],
        [[0, 10, 5]],
        [[0, 1, 3], [5, 6, 4]],
        [[0, 10, 3], [5, 15, 4]],
        [[0, 10, 7], [5, 15, 7]],
        [[-10**9, -10**9 + 5, 10**6], [10**9, 10**9 + 5, 10**6]],
        [[0, 100, 1], [1, 2, 100], [99, 101, 100]],
        [[-5, 5, 9], [-5, 5, 9], [-5, 5, 9]],
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        intervals = []
        for _ in range(n):
            l = rng.randint(-20, 20)
            r = l + rng.randint(0, 10)
            w = rng.randint(1, 20)
            intervals.append([l, r, w])
        cases.append(intervals)
    return [(case,) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(300):
            l = rng.randint(-10**6, 10**6)
            r = l + rng.randint(0, 1000)
            w = rng.randint(1, 10**6)
            intervals.append([l, r, w])
        cases.append(intervals)
    return [(case,) for case in cases]
