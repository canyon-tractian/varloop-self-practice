import random

SPEC = '''
range_chmin_order_statistic_streaming(n, a, ops)

You are given an array a of length n, with integer values 0 <= a[i] <= 10^9. You are given a list ops of length m. Each operation is either:
- ("chmin", l, r, v): for every index i with l <= i <= r, replace a[i] by min(a[i], v). Here 0 <= l <= r < n and 0 <= v <= 10^9.
- ("kth", k): ask for the kth smallest value in the current array, where 1 <= k <= n.

The function returns a list containing the answers to all "kth" operations, in the order they appear. "chmin" operations produce no output.

All operations are valid for the current state. Indices are 0-based. Values are integers.

Input size limits: n and m are at most 200000. The three largest test cases each have n = 200000 and m = 200000, so the total number of operations across them is at most 600000. A correct solution must finish all three largest cases in about one second.

Worked example:
range_chmin_order_statistic_streaming(5, [5, 1, 4, 1, 3], [("chmin", 0, 2, 2), ("kth", 2), ("chmin", 2, 4, 2), ("kth", 1), ("kth", 5)])
returns [1, 1, 2].
'''

ENTRY = "range_chmin_order_statistic_streaming"


def brute(n, a, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == "chmin":
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif op[0] == "kth":
            _, k = op
            s = sorted(arr)
            out.append(s[k - 1])
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], [("kth", 1)]),
        (1, [7], [("chmin", 0, 0, 3), ("kth", 1)]),
        (1, [0], [("chmin", 0, 0, 10**9), ("kth", 1)]),
        (2, [5, 5], [("kth", 1), ("kth", 2)]),
        (3, [9, 9, 9], [("chmin", 0, 2, 4), ("kth", 2)]),
        (4, [0, 10**9, 5, 5], [("kth", 1), ("kth", 4)]),
        (5, [9, 8, 7, 6, 5], [("chmin", 0, 4, 7), ("kth", 3)]),
        (5, [2, 2, 2, 2, 2], [("kth", 1), ("kth", 3), ("kth", 5)]),
        (6, [1, 2, 3, 4, 5, 6], [("chmin", 1, 4, 10), ("kth", 3)]),
        (6, [8, 1, 8, 1, 8, 1], [("chmin", 0, 5, 2), ("kth", 4)]),
        (7, [3, 1, 4, 1, 5, 9, 2], [("kth", 4), ("chmin", 0, 6, 2), ("kth", 4)]),
        (8, [10**9, 0, 10**9, 0, 10**9, 0, 10**9, 0], [("chmin", 0, 7, 5), ("kth", 4)]),
        (8, [4, 4, 1, 1, 4, 4, 1, 1], [("kth", 2), ("kth", 5), ("kth", 8)]),
        (9, [6, 6, 6, 6, 6, 6, 6, 6, 6], [("chmin", 2, 6, 0), ("kth", 5)]),
    ]
    for _ in range(18):
        n = rng.randint(0, 9)
        a = [rng.randint(0, 10) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 9)):
            if n == 0:
                break
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 10)
                ops.append(("chmin", l, r, v))
            else:
                k = rng.randint(1, n)
                ops.append(("kth", k))
        cases.append((n, a, ops))
    return cases


def gen_large(rng):
    cases = []
    n = 200000
    m = 200000
    for _ in range(3):
        a = [rng.randint(0, 10**9) for _ in range(n)]
        ops = []
        for _ in range(m):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 10**9)
                ops.append(("chmin", l, r, v))
            else:
                k = rng.randint(1, n)
                ops.append(("kth", k))
        cases.append((n, a, ops))
    return cases
