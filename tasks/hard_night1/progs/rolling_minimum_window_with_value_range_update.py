import random

SPEC = '''
rolling_minimum_window_with_value_range_update(n, a, ops)

You are given an array a of length n and a sequence of operations. Indices are inclusive and 0-based.

Operations are tuples in ops:
- ("add", l, r, delta): for every i with l <= i <= r, set a[i] = a[i] + delta.
- ("chmin_inc", l, r, delta, cap): for every i with l <= i <= r, set a[i] = min(a[i] + delta, cap).
- ("kth", l, r, k): append the kth smallest element of a[l:r+1], using 1-based k, to the answer list.

The function must return a list of integers containing the answers to all "kth" operations, in the order they appear. All other operations produce no output. Operations are applied sequentially. The input array may be treated as mutable by the implementation, but the returned value is only the answer list.

Input size limits:
- 0 <= n <= 150000
- len(a) == n
- -10**9 <= a[i] <= 10**9
- 0 <= len(ops) <= 150000
- For every operation, 0 <= l <= r < n.
- For every "kth" operation, 1 <= k <= r - l + 1.
- delta and cap are integers in [-10**9, 10**9].
- Intermediate values may exceed 32-bit range; Python integers are used.
- The largest inputs must be processed in about one second.

Worked example:
n = 5
a = [5, 1, 4, 1, 5]
ops = [
    ("add", 0, 2, 10),
    ("chmin_inc", 1, 3, 100, 3),
    ("kth", 0, 4, 2),
    ("kth", 0, 4, 5),
]

After the operations, a = [15, 3, 3, 3, 5].
The 2nd smallest element is 3 and the 5th smallest element is 15.
Return [3, 15].
'''

ENTRY = "rolling_minimum_window_with_value_range_update"

def brute(n, a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        kind = op[0]
        if kind == "add":
            _, l, r, delta = op
            for i in range(l, r + 1):
                arr[i] += delta
        elif kind == "chmin_inc":
            _, l, r, delta, cap = op
            for i in range(l, r + 1):
                value = arr[i] + delta
                arr[i] = value if value < cap else cap
        elif kind == "kth":
            _, l, r, k = op
            ordered = sorted(arr[l:r + 1])
            answers.append(ordered[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], []),
        (1, [7], [("kth", 0, 0, 1)]),
        (3, [2, 2, 2], [("kth", 0, 2, 1), ("kth", 0, 2, 2), ("kth", 0, 2, 3)]),
        (3, [5, 1, 4], [("kth", 0, 2, 1), ("kth", 0, 2, 2), ("kth", 0, 2, 3)]),
        (4, [10, 20, 30, 40], [("add", 0, 3, -5), ("kth", 0, 3, 2)]),
        (3, [100, 200, 300], [("chmin_inc", 0, 2, 1000, 150), ("kth", 0, 2, 1), ("kth", 0, 2, 2), ("kth", 0, 2, 3)]),
        (3, [100, 200, 300], [("chmin_inc", 0, 2, -50, 150), ("kth", 0, 2, 1), ("kth", 0, 2, 2), ("kth", 0, 2, 3)]),
        (2, [-100, 100], [("add", 0, 1, -50), ("kth", 0, 1, 1), ("kth", 0, 1, 2)]),
        (2, [-100, 100], [("chmin_inc", 0, 1, -1000, -50), ("kth", 0, 1, 1), ("kth", 0, 1, 2)]),
        (5, [1, 2, 3, 4, 5], [("add", 1, 3, 100), ("kth", 0, 4, 3)]),
        (5, [1, 2, 3, 4, 5], [("chmin_inc", 0, 4, -100, 2), ("kth", 0, 4, 1), ("kth", 0, 4, 5)]),
        (4, [9, 9, 9, 9], [("add", 0, 1, 1), ("add", 2, 3, 2), ("kth", 0, 3, 2), ("kth", 0, 3, 4)]),
        (3, [0, 0, 0], [("chmin_inc", 0, 2, 5, 0), ("kth", 0, 2, 1)]),
        (3, [0, 0, 0], [("chmin_inc", 0, 2, -5, 0), ("kth", 0, 2, 1)]),
        (2, [10**9, -10**9], [("kth", 0, 1, 1), ("kth", 0, 1, 2)]),
        (2, [10**9, -10**9], [("add", 0, 1, -10**9), ("kth", 0, 1, 1), ("kth", 0, 1, 2)]),
        (3, [5, 5, 5], [("add", 0, 2, -10), ("chmin_inc", 0, 2, 100, -1), ("kth", 0, 2, 2)]),
        (1, [-10**9], [("chmin_inc", 0, 0, 10**9, 10**9), ("kth", 0, 0, 1)]),
        (1, [10**9], [("chmin_inc", 0, 0, 10**9, -10**9), ("kth", 0, 0, 1)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 5)
        a = [rng.randint(-20, 20) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            choice = rng.random()
            if choice < 0.35:
                ops.append(("add", l, r, rng.randint(-10, 10)))
            elif choice < 0.70:
                ops.append(("chmin_inc", l, r, rng.randint(-10, 10), rng.randint(-20, 20)))
            else:
                k = rng.randint(1, r - l + 1)
                ops.append(("kth", l, r, k))
        cases.append((n, a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        ops = []
        for _ in range(120000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            choice = rng.random()
            if choice < 0.35:
                ops.append(("add", l, r, rng.randint(-1000, 1000)))
            elif choice < 0.70:
                ops.append(("chmin_inc", l, r, rng.randint(-1000, 1000), rng.randint(-10**9, 10**9)))
            else:
                k = rng.randint(1, r - l + 1)
                ops.append(("kth", l, r, k))
        cases.append((n, a, ops))
    return cases
