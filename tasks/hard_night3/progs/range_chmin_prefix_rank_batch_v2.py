import random

SPEC = '''
range_chmin_prefix_rank_batch_v2(a, ops)

You are given a static integer array `a` of length `n`. Operations are applied in order.
Each operation in `ops` is one of:
- ("chmin", l, r, v): for every index i with l <= i <= r, set a[i] = min(a[i], v).
- ("query", p, k): among the first p elements a[0:p], find the kth smallest value, with k 1-based.

Return a list of integers, one answer per query, in query order.

Rules:
- Indices are 0-based. For chmin, l <= r. For query, 1 <= p <= n and 1 <= k <= p.
- Values are integers. Updates are not undone.
- The solution must handle n <= 200000 and len(ops) <= 200000 within about one second.
- Only plain Python literals are used for arguments and return values.

Worked example:
a = [5, 1, 4, 2]
ops = [("chmin", 0, 2, 3), ("query", 4, 2), ("query", 2, 1)]
After the chmin operation, a = [3, 1, 3, 2].
The first query asks for the 2nd smallest value in [3, 1, 3, 2], which is 2.
The second query asks for the 1st smallest value in [3, 1], which is 1.
Return [2, 1].
'''

ENTRY = "range_chmin_prefix_rank_batch_v2"

def brute(a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        if op[0] == "chmin":
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        else:
            _, p, k = op
            vals = sorted(arr[:p])
            answers.append(vals[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [("query", 1, 1)]),
        ([3, 3, 3], [("query", 3, 2)]),
        ([5, 1, 4, 2], [("chmin", 0, 2, 3), ("query", 4, 2), ("query", 2, 1)]),
        ([9, 8, 7, 6], [("chmin", 1, 2, 100), ("query", 4, 4)]),
        ([0, 0, 0], [("chmin", 0, 2, 5), ("query", 3, 1)]),
        ([10, 20, 30, 40], [("chmin", 0, 3, 25), ("query", 4, 2)]),
        ([4], [("chmin", 0, 0, 1), ("query", 1, 1)]),
        ([2, 2, 2, 2], [("query", 4, 4), ("chmin", 0, 3, 1), ("query", 4, 1)]),
        ([1, 2, 3], [("query", 3, 3), ("chmin", 0, 1, 10), ("query", 3, 2)]),
    ]
    for _ in range(25):
        n = rng.randint(1, 8)
        a = [rng.randint(0, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 10)):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("chmin", l, r, rng.randint(0, 5)))
            else:
                p = rng.randint(1, n)
                k = rng.randint(1, p)
                ops.append(("query", p, k))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        ops = []
        for _ in range(200000):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("chmin", l, r, rng.randint(0, 10 ** 9)))
            else:
                p = rng.randint(1, n)
                k = rng.randint(1, p)
                ops.append(("query", p, k))
        cases.append((a, ops))
    return cases
