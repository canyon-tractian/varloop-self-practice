SPEC = '''
sliding_window_pair_sum_quantile

Signature:
    sliding_window_pair_sum_quantile(a, w, k, ops) -> list

Inputs:
    a: list of n integers, 0 <= n <= 100000.
    w: integer window size, 1 <= w <= 2000.
    k: 1-based rank, 1 <= k <= w - 1 when w >= 2.
    ops: list of operations, length at most 100000.

Operations:
    ("set", j, x): replace the j-th element of the current window (0-based) with x.
    ("evict",): remove the leftmost element of the current window and append the next
        element from the original array a, if one exists. Otherwise it is a no-op.
    ("query",): compute the kth-smallest adjacent-pair sum within the current window.

Rules:
    The initial window is the first min(w, n) elements of a.
    Adjacent-pair sums are window[i] + window[i + 1] for i in [0, len(window) - 2].
    "set" changes only the current window element, not the original array.
    "query" returns None when the current window has fewer than 2 elements.
    Otherwise "query" returns the kth-smallest adjacent-pair sum, 1-based.
    The function returns a list containing the result of every "query" operation, in order.

Limits:
    n up to 100000, w up to 2000, ops up to 100000, values up to 10^9.
    The solution must handle the largest sizes in about a second.

Worked example:
    a = [1, 2, 3, 4], w = 2, k = 1
    ops = [("query",), ("set", 0, 10), ("query",), ("evict",), ("query",)]
    Output: [3, 12, 5]
'''

ENTRY = "sliding_window_pair_sum_quantile"

def brute(a, w, k, ops):
    a = list(a)
    window = a[:w] if w >= 1 else []
    next_idx = len(window)
    out = []
    for op in ops:
        if op[0] == "set":
            _, j, x = op
            window[j] = x
        elif op[0] == "evict":
            if len(window) > 1 and next_idx < len(a):
                window.pop(0)
                window.append(a[next_idx])
                next_idx += 1
        elif op[0] == "query":
            sums = [window[i] + window[i + 1] for i in range(len(window) - 1)]
            if not sums:
                out.append(None)
            else:
                out.append(sorted(sums)[k - 1])
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    return [
        ([], 1, 1, [("query",)]),
        ([5], 1, 1, [("query",)]),
        ([5], 2, 1, [("query",)]),
        ([1, 2], 2, 1, [("query",)]),
        ([1, 2], 2, 1, [("set", 0, 10), ("query",)]),
        ([1, 2, 3], 2, 1, [("evict",), ("query",)]),
        ([1, 2, 3], 2, 1, [("evict",), ("evict",), ("query",)]),
        ([5, 5, 5], 2, 1, [("query",)]),
        ([1, 2, 3, 4, 5], 3, 2, [("query",)]),
        ([1, 2, 3, 4, 5], 3, 1, [("query",)]),
        ([10, 20, 30], 3, 2, [("set", 1, 100), ("query",)]),
        ([1, 2, 3, 4], 4, 2, [("query",)]),
        ([1, 2, 3, 4], 4, 3, [("query",)]),
        ([1, 2, 3, 4, 5], 4, 1, [("evict",), ("query",)]),
        ([1, 2, 3, 4, 5], 4, 2, [("evict",), ("query",)]),
        ([10**9, 10**9], 2, 1, [("query",)]),
        ([-10**9, -10**9], 2, 1, [("query",)]),
        ([1, 2, 3, 4, 5, 6], 3, 1, [("set", 0, 100), ("query",), ("evict",), ("query",)]),
        ([1, 2, 3, 4, 5, 6], 3, 2, [("set", 0, 100), ("query",), ("evict",), ("query",)]),
        ([7, 7, 7, 7], 4, 2, [("query",)]),
        ([1, 2, 3, 4, 5], 5, 3, [("query",)]),
        ([1, 2, 3, 4, 5], 5, 4, [("query",)]),
        ([1, 2, 3, 4, 5], 5, 2, [("set", 2, 100), ("query",)]),
        ([1, 2, 3, 4, 5], 5, 3, [("set", 2, 100), ("query",)]),
        ([2, 4, 6, 8], 2, 1, [("evict",), ("evict",), ("query",)]),
        ([1, 2, 3, 4, 5, 6, 7], 4, 2, [("query",)]),
        ([1, 2, 3, 4, 5, 6, 7], 4, 3, [("query",)]),
        ([1, 2, 3, 4, 5, 6, 7], 4, 1, [("evict",), ("query",)]),
        ([1, 2, 3, 4, 5, 6, 7], 4, 2, [("evict",), ("query",)]),
        ([1, 2, 3, 4, 5, 6, 7], 4, 3, [("evict",), ("query",)]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        w = 2000
        k = 1000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        ops = []
        for _ in range(60000):
            r = rng.random()
            if r < 0.45:
                ops.append(("set", rng.randrange(w), rng.randint(-10**9, 10**9)))
            elif r < 0.75:
                ops.append(("evict",))
            else:
                ops.append(("query",))
        cases.append((a, w, k, ops))
    return cases
