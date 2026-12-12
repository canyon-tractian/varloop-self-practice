import random
import itertools

SPEC = '''
slope_trick_range_chmin_prefix_cap(n, t, cap, ops) -> int

Choose nonnegative integers x[0..n-1] to minimize sum_i (x[i] - t[i])^2.
Let p[i] = x[0] + ... + x[i]. After applying the operations in order, every
prefix p[i] must satisfy p[i] <= cap[i] for all i.

Operations are inclusive 0-based triples (l, r, v): for every i in [l, r],
cap[i] becomes min(cap[i], v). Operations are applied in the given order.

Input limits: 0 <= n <= 200000; 0 <= len(ops) <= 200000; 0 <= t[i], cap[i], v <= 10^9;
0 <= l <= r < n. The solution must handle the largest sizes in about a second.
Return only the minimal integer cost, not the chosen x values.

Worked example:
slope_trick_range_chmin_prefix_cap(2, [1, 2], [1, 1], []) == 2
because x = [0, 1] is feasible (p = [0, 1]) and costs (0-1)^2 + (1-2)^2 = 2.
'''

ENTRY = "slope_trick_range_chmin_prefix_cap"


def brute(n, t, cap, ops):
    cap_list = list(cap)
    for op in ops:
        l, r, v = op
        for i in range(l, r + 1):
            if v < cap_list[i]:
                cap_list[i] = v

    best = None
    for x in itertools.product(*[range(0, cap_list[i] + 1) for i in range(n)]):
        p = 0
        ok = True
        for i in range(n):
            p += x[i]
            if p > cap_list[i]:
                ok = False
                break
        if not ok:
            continue
        cost = sum((x[i] - t[i]) ** 2 for i in range(n))
        if best is None or cost < best:
            best = cost
    return 0 if best is None else best


def gen_small(rng):
    fixed = [
        (0, [], [], []),
        (1, [0], [0], []),
        (1, [7], [0], []),
        (1, [7], [10], []),
        (1, [3], [2], []),
        (2, [1, 2], [1, 1], []),
        (2, [1, 1], [1, 2], []),
        (2, [0, 0], [5, 5], []),
        (2, [2, 2], [0, 0], []),
        (3, [1, 1, 1], [1, 2, 3], []),
        (3, [2, 0, 2], [0, 1, 0], []),
        (3, [1, 2, 3], [3, 2, 1], [(0, 2, 0)]),
        (3, [1, 2, 3], [3, 2, 1], [(1, 1, 0)]),
        (3, [1, 2, 3], [3, 2, 1], [(0, 2, 100)]),
        (3, [1, 2, 3], [3, 2, 1], [(0, 1, 2), (1, 2, 1)]),
        (4, [1, 2, 3, 4], [4, 3, 2, 1], [(0, 3, 2)]),
        (4, [4, 3, 2, 1], [1, 2, 3, 4], [(0, 0, 0), (3, 3, 0)]),
        (2, [5, 5], [1, 1], [(0, 1, 1), (0, 1, 0)]),
        (2, [1, 1], [2, 2], [(0, 1, 1)]),
        (3, [0, 0, 0], [0, 0, 0], [(0, 2, 5)]),
    ]
    out = list(fixed)
    while len(out) < 30:
        n = rng.randint(0, 4)
        t = [rng.randint(0, 2) for _ in range(n)]
        cap = [rng.randint(0, 2) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 3)):
            l = rng.randint(0, n - 1) if n else 0
            r = rng.randint(l, n - 1) if n else 0
            ops.append((l, r, rng.randint(0, 2)))
        out.append((n, t, cap, ops))
    return out


def gen_large(rng):
    n = 200000
    t1 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    cap1 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    ops1 = []
    for _ in range(200000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        ops1.append((l, r, rng.randint(0, 10 ** 9)))
    t2 = [0] * n
    cap2 = [10 ** 9] * n
    ops2 = []
    for _ in range(200000):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        ops2.append((l, r, 0))
    t3 = [10 ** 9] * n
    cap3 = [0] * n
    ops3 = []
    return [(n, t1, cap1, ops1), (n, t2, cap2, ops2), (n, t3, cap3, ops3)]
