SPEC = '''
window_mode_kth_rank_extremes(n, a, W, ops)

You are given an array a of length n with integer colors in [0, 99], a fixed sliding window size W, and a sequence of operations.

Return a list of [color, count] pairs, one for each query operation, in the order the queries appear. Set operations produce no output.

Rules:
- 0 <= n <= 200000.
- 1 <= W <= n.
- a has length n and every value is an integer in [0, 99].
- ops has length at most 30000.
- Each op is either:
  - ("set", i, v): set a[i] to v. 0 <= i < n and 0 <= v <= 99.
  - ("query", l, k): consider the window a[l:l+W]. 0 <= l <= n-W and 1 <= k <= 100.
- For a query, count how many times each distinct color appears in the window.
- Sort distinct colors by count descending, breaking ties by color ascending.
- If k is at most the number of distinct colors in the window, append [color, count] for the kth color in that sorted order.
- Otherwise append [-1, 0].
- The solution must handle the largest sizes in about a second.

Worked example:
window_mode_kth_rank_extremes(5, [1, 2, 2, 3, 3], 3,
    [("query", 0, 1), ("set", 0, 3), ("query", 0, 1), ("query", 0, 2)])
returns [[2, 2], [2, 2], [3, 1]].
'''

ENTRY = "window_mode_kth_rank_extremes"


def brute(n, a, W, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == "set":
            _, i, v = op
            arr[i] = v
        else:
            _, l, k = op
            window = arr[l:l + W]
            counts = {}
            for x in window:
                counts[x] = counts.get(x, 0) + 1
            ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
            if 1 <= k <= len(ordered):
                color, count = ordered[k - 1]
                out.append([color, count])
            else:
                out.append([-1, 0])
    return out


def gen_small(rng):
    cases = [
        (1, [5], 1, [("query", 0, 1)]),
        (2, [1, 2], 2, [("query", 0, 1), ("query", 0, 2), ("query", 0, 3)]),
        (3, [7, 7, 7], 3, [("query", 0, 1), ("query", 0, 2)]),
        (4, [1, 1, 2, 2], 2, [("query", 0, 1), ("query", 1, 1), ("query", 2, 1)]),
        (5, [1, 2, 3, 4, 5], 5, [("query", 0, 1), ("query", 0, 5), ("query", 0, 6)]),
        (4, [9, 9, 9, 1], 3, [("set", 3, 9), ("query", 0, 1), ("query", 1, 1)]),
        (4, [1, 2, 3, 4], 4, [("set", 0, 4), ("query", 0, 1)]),
        (6, [1, 2, 1, 2, 1, 2], 4, [("query", 0, 1), ("query", 1, 1), ("query", 2, 1)]),
        (5, [3, 3, 3, 3, 3], 5, [("query", 0, 1), ("query", 0, 2)]),
        (2, [5, 5], 1, [("query", 0, 1), ("query", 1, 1)]),
        (3, [1, 2, 1], 2, [("query", 0, 1), ("query", 1, 1)]),
        (4, [2, 2, 2, 1], 3, [("query", 0, 1), ("query", 0, 2), ("query", 0, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 7)
        a = [rng.randint(0, 3) for _ in range(n)]
        W = rng.randint(1, n)
        ops = []
        for _ in range(rng.randint(1, 6)):
            if rng.random() < 0.35:
                ops.append(("set", rng.randint(0, n - 1), rng.randint(0, 3)))
            else:
                ops.append(("query", rng.randint(0, n - W), rng.randint(1, 4)))
        cases.append((n, a, W, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        W = 10000
        a = [rng.randint(0, 99) for _ in range(n)]
        ops = []
        for _ in range(30000):
            if rng.random() < 0.30:
                ops.append(("set", rng.randint(0, n - 1), rng.randint(0, 99)))
            else:
                ops.append(("query", rng.randint(0, n - W), rng.randint(1, 100)))
        cases.append((n, a, W, ops))
    return cases
