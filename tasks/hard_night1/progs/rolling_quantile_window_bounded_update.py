SPEC = '''
rolling_quantile_window_bounded_update(a, w, k, updates)

You are given an integer array a of length n, a window size w, a 1-based rank k, and a list of point updates.

Process steps t = 0, 1, ..., n-1. At the start of step t, apply every update whose first element equals t, in the order they appear in updates, by setting a[i] = v. After applying updates for step t, if t >= w - 1, compute the kth smallest value of the current window a[t-w+1:t+1] after all updates applied up to and including step t. Otherwise the output for step t is None.

Return a list of length n: for t < w - 1 the value is None; otherwise it is the kth smallest integer in the current window.

Rules:
- 0 <= n <= 200000. If n = 0, then w = 1, k = 1, and updates = []. Otherwise 1 <= w <= n.
- 1 <= k <= w.
- a contains n integers, each in [-1000000000, 1000000000].
- updates has at most 2000 elements. Each update is a tuple (t, i, v) with 0 <= t < n, 0 <= i < n, and v in [-1000000000, 1000000000].
- Multiple updates may target the same index, the same step, or future indices. Updates are applied in list order at their scheduled step, before that step is evaluated.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [5, 1, 4, 2, 3], w = 3, k = 2, updates = [(2, 0, 9)]
Step 0: window not full -> None
Step 1: window not full -> None
Step 2: apply a[0] = 9; window a[0:3] = [9, 1, 4]; kth smallest with k = 2 is 4
Step 3: window a[1:4] = [1, 4, 2]; kth smallest with k = 2 is 2
Step 4: window a[2:5] = [4, 2, 3]; kth smallest with k = 2 is 3
Return [None, None, 4, 2, 3]
'''

ENTRY = "rolling_quantile_window_bounded_update"

def brute(a, w, k, updates):
    a = list(a)
    n = len(a)
    if n == 0:
        return []
    by_t = {}
    for op in updates:
        t, i, v = op
        if t not in by_t:
            by_t[t] = []
        by_t[t].append((i, v))
    out = []
    for t in range(n):
        for i, v in by_t.get(t, ()):
            a[i] = v
        if t < w - 1:
            out.append(None)
        else:
            out.append(sorted(a[t - w + 1:t + 1])[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], 1, 1, []),
        ([7], 1, 1, []),
        ([7], 1, 1, [(0, 0, 9)]),
        ([3, 1, 2], 3, 2, []),
        ([3, 1, 2], 2, 1, []),
        ([3, 1, 2], 2, 2, []),
        ([5, 5, 5, 5], 4, 2, []),
        ([5, 5, 5, 5], 4, 4, []),
        ([-100, 0, 100], 3, 2, []),
        ([-100, 0, 100], 3, 1, []),
        ([-100, 0, 100], 3, 3, []),
        ([1, 2, 3, 4, 5], 5, 3, [(0, 4, 9)]),
        ([1, 2, 3, 4, 5], 5, 3, [(4, 0, 9)]),
        ([1, 2, 3, 4, 5], 2, 2, [(1, 0, 9), (1, 1, 8)]),
        ([1, 2, 3, 4, 5], 3, 1, [(2, 2, -10)]),
        ([1, 2, 3, 4, 5], 3, 3, [(2, 0, -10), (2, 1, -10), (2, 2, -10)]),
        ([2, 2, 1, 1, 2], 3, 2, []),
        ([2, 2, 1, 1, 2], 3, 1, []),
        ([2, 2, 1, 1, 2], 3, 3, []),
        ([9, 8, 7, 6, 5, 4], 4, 2, [(5, 5, 100)]),
        ([9, 8, 7, 6, 5, 4], 4, 3, [(0, 0, -100), (5, 5, 100)]),
        ([4, 4, 4, 4, 4, 4], 6, 5, [(3, 3, 1)]),
        ([4, 4, 4, 4, 4, 4], 6, 1, [(3, 3, 1)]),
        ([1, 2, 3, 4, 5, 6, 7], 7, 4, [(6, 6, 100), (0, 0, -100)]),
        ([1, 2, 3, 4, 5, 6, 7], 7, 7, [(0, 6, -100)]),
    ]
    for _ in range(12):
        n = rng.randint(1, 7)
        w = rng.randint(1, n)
        k = rng.randint(1, w)
        a = [rng.randint(-20, 20) for _ in range(n)]
        updates = []
        for _ in range(rng.randint(0, 3)):
            t = rng.randint(0, n - 1)
            i = rng.randint(0, n - 1)
            v = rng.randint(-20, 20)
            updates.append((t, i, v))
        cases.append((a, w, k, updates))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        w = 2000
        k = rng.randint(1, w)
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        updates = []
        for _ in range(2000):
            t = rng.randint(0, n - 1)
            i = rng.randint(0, n - 1)
            v = rng.randint(-1000000000, 1000000000)
            updates.append((t, i, v))
        cases.append((a, w, k, updates))
    return cases
