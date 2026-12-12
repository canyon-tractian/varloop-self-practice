```python
import itertools
import collections

SPEC = '''
tree_dependent_width_schedule_feasibility(n, parent, weight, color, interval, width)

You are given a rooted tree of n nodes numbered 0..n-1. parent[0] = -1, and for i >= 1, parent[i] < i. Node i has a positive integer weight weight[i], a nonnegative integer color color[i], and an inclusive integer ready interval interval[i] = [lo, hi].

A schedule assigns an integer ready time r[i] to every node. It is valid iff:
1. lo <= r[i] <= hi for every i.
2. For every non-root i, r[i] >= r[parent[i]] + weight[i]. The root has no dependency.
3. Two nodes of the same color cannot be ready at the same time.
4. At most width nodes are ready at any integer time.

Return the minimum integer T such that a valid schedule exists with r[i] <= T for all i. Return -1 if no valid schedule exists. Return 0 when n = 0.

Input limits: 0 <= n <= 200000; weights are positive integers; intervals satisfy 0 <= lo <= hi <= 10^9; colors are nonnegative integers; width is a positive integer. The solution must handle n = 200000 in about one second.

Worked example:
tree_dependent_width_schedule_feasibility(3, [-1, 0, 0], [1, 2, 3], [0, 0, 1], [[0, 10], [0, 10], [0, 10]], 1)
returns 3, using r = [0, 2, 3].
'''

ENTRY = "tree_dependent_width_schedule_feasibility"


def brute(n, parent, weight, color, interval, width):
    if n == 0:
        return 0
    ranges = [list(range(lo, hi + 1)) for lo, hi in interval]
    best = None
    for r in itertools.product(*ranges):
        ok = True
        for i in range(1, n):
            if r[i] < r[parent[i]] + weight[i]:
                ok = False
                break
        if not ok:
            continue
        seen_color_time = set()
        for i in range(n):
            key = (color[i], r[i])
            if key in seen_color_time:
                ok = False
                break
            seen_color_time.add(key)
        if not ok:
            continue
        counts = {}
        for t in r:
            counts[t] = counts.get(t, 0) + 1
            if counts[t] > width:
                ok = False
                break
        if not ok:
            continue
        t = max(r)
        if best is None or t < best:
            best = t
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (0, [], [], [], [], 1),
        (1, [-1], [1], [0], [[5, 7]], 1),
        (1, [-1], [1], [0], [[3, 3]], 1),
        (2, [-1, 0], [1, 2], [0, 1], [[0, 5], [0, 5]], 1),
        (2, [-1, 0], [1, 2], [0, 0], [[0, 5], [0, 5]], 1),
        (2, [-1, 0], [1, 2], [0, 0], [[0, 1], [0, 1]], 1),
        (3, [-1, 0, 0], [1, 2, 3], [0, 0, 1], [[0, 10], [0, 10], [0, 10]], 1),
        (3, [-1, 0, 0], [1, 2, 3], [0, 0, 0], [[0, 10], [0, 10], [0, 10]], 1),
        (4, [-1, 0, 1, 1], [1, 1, 1, 1], [0, 1, 2, 3], [[0, 10], [0, 10], [0, 10], [0, 10]], 2),
        (4, [-1, 0, 1, 1], [1, 1, 1, 1], [0, 1, 2, 2], [[0, 10], [0, 10], [0, 10], [0, 10]], 2),
        (2, [-1, 0], [1, 1], [0, 0], [[0, 0], [0, 0]], 1),
        (2, [-1, 0], [1, 1], [0, 0], [[0, 0], [1, 1]], 1),
        (3, [-1, 0, 1], [1, 1, 1], [0, 1, 2], [[0, 0], [1, 1], [2, 2]], 1),
        (3, [-1, 0, 1], [1, 1, 1], [0, 1, 2], [[0, 0], [1, 2], [2, 2]], 1),
        (3, [-1, 0, 1], [1, 1, 1], [0, 1, 2], [[0, 0], [2, 2], [2, 2]], 1),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        weight = [rng.randint(1, 2) for _ in range(n)]
        color = [rng.randint(0, 1) for _ in range(n)]
        interval = []
        for _ in range(n):
            lo = rng.randint(0, 3)
            hi = lo + rng.randint(0, 2)
            interval.append([lo, hi])
        width = rng.randint(1, 3)
        cases.append((n, parent, weight, color, interval, width))
    return cases


def gen_large(rng):
    cases = []

    n = 200000
    parent = [-1] + list(range(n - 1))
    weight = [1] * n
    color = list(range(n))
    interval = [[0, 10 ** 9] for _ in range(n)]
    cases.append((n, parent, weight, color, interval, 2))

    n = 200000
    parent = [0] * n
    parent[0] = -1
    weight = [1] * n
    color = [0] *