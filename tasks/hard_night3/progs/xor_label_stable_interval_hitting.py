import random

SPEC = '''
xor_label_stable_interval_hitting(intervals, required, point_weight)

Given a list of inclusive integer intervals `intervals`, each interval is a tuple `(l, r, label)` with `l <= r`. Labels are xor-labels: nonnegative integer bit masks; only label equality matters. `required` is a dict mapping label -> nonnegative integer depth. `point_weight` maps every candidate coordinate to a nonnegative integer weight.

Candidate points are the sorted set of all interval endpoints `l` and `r`. A candidate point `p` hits an interval `(l, r, label)` iff `l <= p <= r`. The contribution of `p` to a label `v` is the number of intervals with label `v` that contain `p`.

Choose a subset of candidate points minimizing the sum of their weights so that, for every label `v`, the total contribution to `v` equals `required.get(v, 0)`. Return the chosen points as a sorted list of integers. If several minimum-weight feasible subsets exist, return the one whose sorted point list is lexicographically smallest. If no feasible subset exists, return `None`.

Limits: `0 <= len(intervals) <= 40`; at most 3 distinct labels; every required depth is between 0 and 2; coordinates are integers between `-10**6` and `10**6`; weights are integers between 0 and 100. The solution must handle the largest inputs in about a second.

Worked example:
intervals = [(0, 10, 1), (2, 8, 1)]
required = {1: 2}
point_weight = {0: 5, 10: 5, 2: 1, 8: 1}
returns [2]
because point 2 lies in both intervals and contributes 2 to label 1 at total weight 1.
'''

ENTRY = "xor_label_stable_interval_hitting"


def brute(intervals, required, point_weight):
    cand = sorted({p for iv in intervals for p in (iv[0], iv[1])})
    contrib = []
    for p in cand:
        c = {}
        for l, r, lab in intervals:
            if l <= p <= r:
                c[lab] = c.get(lab, 0) + 1
        contrib.append(c)

    labels = set(required) | {iv[2] for iv in intervals}
    best = None
    best_points = None
    n = len(cand)
    for mask in range(1, 1 << n):
        total = {lab: 0 for lab in labels}
        weight = 0
        points = []
        for i, p in enumerate(cand):
            if (mask >> i) & 1:
                weight += point_weight[p]
                points.append(p)
                for lab, cnt in contrib[i].items():
                    total[lab] = total.get(lab, 0) + cnt
        ok = True
        for lab in labels:
            if total.get(lab, 0) != required.get(lab, 0):
                ok = False
                break
        if ok:
            key = (weight, tuple(points))
            if best is None or key < best:
                best = key
                best_points = points
    return best_points


def gen_small(rng):
    cases = [
        ([], {}, {}),
        ([], {0: 0}, {}),
        ([(0, 10, 5)], {5: 1}, {0: 3, 10: 2}),
        ([(0, 10, 5)], {5: 2}, {0: 3, 10: 2}),
        ([(0, 10, 5)], {5: 3}, {0: 1, 10: 1}),
        ([(0, 1, 7), (5, 6, 7)], {7: 2}, {0: 1, 1: 1, 5: 1, 6: 1}),
        ([(0, 10, 1), (2, 8, 1)], {1: 2}, {0: 5, 10: 5, 2: 1, 8: 1}),
        ([(0, 10, 1), (0, 10, 2)], {1: 1, 2: 1}, {0: 4, 10: 1}),
        ([(0, 10, 1)], {1: 1}, {0: 2, 10: 2}),
        ([(-100, 100, 9)], {9: 2}, {-100: 100, 100: 100}),
        ([(0, 5, 1), (5, 10, 1)], {1: 2}, {0: 1, 5: 1, 10: 1}),
        ([(0, 1, 1)], {1: 3}, {0: 1, 1: 1}),
        ([(0, 1, 1)], {1: 1, 2: 0}, {0: 1, 1: 1}),
        ([(0, 1, 1)], {2: 1}, {0: 1, 1: 1}),
        ([(0, 1, 1), (2, 3, 2)], {1: 0, 2: 0}, {0: 1, 1: 1, 2: 1, 3: 1}),
        ([(5, 5, 3)], {3: 1}, {5: 7}),
        ([(0, 10, 1), (0, 10, 1)], {1: 2}, {0: 1, 10: 1}),
        ([(0, 10, 1), (20, 30, 1)], {1: 1}, {0: 1, 10: 1, 20: 1, 30: 1}),
        ([(10 ** 6, 10 ** 6 + 5, 4)], {4: 1}, {10 ** 6: 9, 10 ** 6 + 5: 9}),
        ([(0, 10, 1)], {1: 1}, {0: 0, 10: 100}),
        ([], {7: 0}, {}),
        ([(3, 3, 8)], {8: 2}, {3: 5}),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 6)
            r = rng.randint(l, l + 3)
            intervals.append((l, r, rng.choice([0, 1, 2])))
        labels = {iv[2] for iv in intervals}
        required = {lab: rng.randint(0, 2) for lab in labels}
        required[9] = 0
        cand = {p for iv in intervals for p in (iv[0], iv[1])}
        point_weight = {p: rng.randint(1, 5) for p in cand}
        cases.append((intervals, required, point_weight))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for i in range(40):
            l = rng.randint(0, 1000)
            r = l + rng.randint(0, 20)
            intervals.append((l, r, i % 3))
        required = {0: 2, 1: 1, 2: 2}
        cand = {p for iv in intervals for p in (iv[0], iv[1])}
        point_weight = {p: rng.randint(1, 10) for p in cand}
        cases.append((intervals, required, point_weight))
    return cases
