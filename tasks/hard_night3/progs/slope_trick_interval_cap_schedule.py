import itertools

SPEC = '''
slope_trick_interval_cap_schedule(n, w, intervals, prefix_caps, updates)

You have n slots numbered 1..n. Each slot i has an upper limit w[i-1] after applying updates.
Choose integer amounts x_i with 0 <= x_i <= w[i-1]. For every prefix p (1-based), the sum
x_1 + ... + x_p must not exceed prefix_caps[p-1].

Each interval in intervals is a triple (l, r, q), 1-based inclusive, meaning the sum
x_l + ... + x_r is needed to be at least q. The cost of that interval is
max(0, q - (x_l + ... + x_r)). Return the minimum possible sum of these costs over all
intervals.

updates is a list of (i, value) pairs applied to w: after updates, slot i has upper limit
value. Updates are valid indices and may set any slot to any nonnegative value.

Return an integer.

Limits: 0 <= n <= 2000; 0 <= len(intervals) <= 2000; 0 <= len(updates) <= 2000;
0 <= w[i] <= 10^9; 0 <= q <= 10^9; 0 <= prefix_caps[p] <= 10^12.
The solution must handle the largest sizes in about one second.

Worked example:
slope_trick_interval_cap_schedule(2, [10, 10], [(1, 2, 15)], [5, 20], [])
returns 10, because the first prefix cap allows at most 5 total weight, so the interval
[1, 2] can receive at most 5 of the required 15.
'''

ENTRY = "slope_trick_interval_cap_schedule"

def brute(n, w, intervals, prefix_caps, updates):
    ww = list(w)
    for i, value in updates:
        ww[i - 1] = value
    best = None
    ranges = [range(0, ww[i] + 1) for i in range(n)]
    for x in itertools.product(*ranges):
        s = 0
        ok = True
        for p in range(1, n + 1):
            s += x[p - 1]
            if s > prefix_caps[p - 1]:
                ok = False
                break
        if not ok:
            continue
        cost = 0
        for l, r, q in intervals:
            got = sum(x[l - 1:r])
            if got < q:
                cost += q - got
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    return [
        (0, [], [], [], []),
        (1, [0], [], [0], []),
        (1, [5], [(1, 1, 3)], [5], []),
        (1, [2], [(1, 1, 5)], [2], []),
        (1, [10], [(1, 1, 3)], [1], []),
        (2, [10, 10], [(1, 2, 15)], [5, 20], []),
        (2, [3, 4], [(1, 2, 10)], [10, 10], []),
        (2, [1, 1], [(1, 1, 1), (2, 2, 1)], [1, 2], []),
        (2, [5, 5], [(1, 2, 20)], [3, 100], []),
        (3, [2, 2, 2], [(1, 3, 10)], [2, 4, 6], []),
        (3, [1, 1, 1], [(1, 2, 2), (2, 3, 2)], [2, 2, 3], []),
        (3, [1, 1, 1], [(1, 2, 2), (2, 3, 2)], [1, 2, 3], []),
        (4, [1, 1, 1, 1], [(1, 4, 5)], [2, 4, 4, 4], []),
        (4, [2, 2, 2, 2], [(1, 4, 9)], [3, 6, 9, 9], []),
        (2, [4, 4], [(1, 2, 9)], [8, 8], [(1, 0)]),
        (2, [4, 4], [(1, 2, 9)], [8, 8], [(2, 0)]),
        (2, [4, 4], [(1, 2, 9)], [8, 8], [(1, 9), (2, 9)]),
        (3, [3, 3, 3], [(1, 2, 5), (2, 3, 5)], [4, 6, 9], []),
        (3, [5, 0, 5], [(1, 3, 10)], [5, 5, 10], []),
        (5, [1, 1, 1, 1, 1], [(1, 5, 6)], [5, 5, 5, 5, 5], []),
        (5, [1, 1, 1, 1, 1], [(1, 5, 5)], [5, 5, 5, 5, 5], []),
        (2, [0, 0], [(1, 2, 1)], [0, 0], []),
        (2, [1, 0], [(1, 2, 2)], [1, 1], []),
        (2, [0, 1], [(1, 2, 2)], [1, 1], []),
        (3, [1, 0, 1], [(1, 3, 3)], [1, 1, 2], []),
        (3, [1, 1, 0], [(1, 3, 3)], [2, 2, 2], []),
        (4, [1, 0, 1, 0], [(1, 4, 3)], [1, 1, 2, 2], []),
        (4, [1, 0, 1, 0], [(1, 4, 2)], [1, 1, 2, 2], []),
        (2, [2, 2], [(1, 1, 3)], [2, 4], []),
        (2, [2, 2], [(2, 2, 3)], [4, 4], []),
    ]

def gen_large(rng):
    n = 2000
    out = []
    for _ in range(3):
        w = [rng.randint(0, 10 ** 9) for _ in range(n)]
        prefix_caps = [rng.randint(0, 10 ** 12) for _ in range(n)]
        intervals = []
        for _ in range(2000):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            q = rng.randint(0, 10 ** 9)
            intervals.append((l, r, q))
        updates = [(rng.randint(1, n), rng.randint(0, 10 ** 9)) for _ in range(2000)]
        out.append((n, w, intervals, prefix_caps, updates))
    return out
