import random

SPEC = '''
rolling_minimum_range_chmin_quantile_query(n, a, ops)

You are given an integer array a of length n and a sequence of operations.
Return a list of integers: one answer for each query operation, in the order the queries appear.

Arguments:
- n: non-negative integer, length of a.
- a: list of n integers.
- ops: list of operation tuples.

Operation tuples:
- ("chmin", l, r, x): for every index i with l <= i <= r, set a[i] = min(a[i], x). Indices are 0-based and inclusive.
- ("kth", l, r, k): return the kth smallest element in a[l..r], where k is 1-based. If k < 1 or k > (r - l + 1), return -1.

Rules:
- All indices satisfy 0 <= l <= r < n.
- All values are integers.
- x is an integer.
- The function must not modify the caller's list a; it may use a copy internally.
- Return only plain Python literals: a list of ints.

Limits:
- 0 <= n <= 50000
- 0 <= len(ops) <= 50000
- 0 <= a[i] <= 49999
- 0 <= x <= 49999
- For valid kth queries, 1 <= k <= r - l + 1.
- A correct solution must handle the largest sizes in about one second.

Worked example:
n = 5
a = [5, 1, 4, 1, 5]
ops = [("chmin", 0, 4, 2), ("kth", 0, 4, 2), ("kth", 1, 3, 1)]

After the chmin operation, a becomes [2, 1, 2, 1, 2].
The 2nd smallest element of [2, 1, 2, 1, 2] is 1.
The 1st smallest element of a[1..3] = [1, 2, 1] is 1.

Return: [1, 1]
'''

ENTRY = "rolling_minimum_range_chmin_quantile_query"


def brute(n, a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        if op[0] == "chmin":
            _, l, r, x = op
            for i in range(l, r + 1):
                if arr[i] > x:
                    arr[i] = x
        elif op[0] == "kth":
            _, l, r, k = op
            window = arr[l:r + 1]
            if k < 1 or k > len(window):
                answers.append(-1)
            else:
                answers.append(sorted(window)[k - 1])
        else:
            raise ValueError("unknown op")
    return answers


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], []),
        (1, [7], [("kth", 0, 0, 1)]),
        (3, [5, 5, 5], [("kth", 0, 2, 2)]),
        (4, [9, 8, 7, 6], [("chmin", 0, 3, 5), ("kth", 0, 3, 1), ("kth", 0, 3, 4)]),
        (2, [10, 20], [("chmin", 0, 1, 0), ("kth", 0, 1, 1)]),
        (2, [10, 20], [("chmin", 0, 1, 1000), ("kth", 0, 1, 2)]),
        (3, [1, 2, 3], [("kth", 0, 2, 4)]),
        (3, [1, 2, 3], [("kth", 0, 2, 0)]),
        (5, [5, 1, 4, 1, 5], [("chmin", 0, 4, 2), ("kth", 0, 4, 2), ("kth", 1, 3, 1)]),
        (6, [0, 0, 0, 0, 0, 0], [("chmin", 0, 5, 9), ("kth", 0, 5, 6)]),
        (6, [9, 8, 7, 6, 5, 4], [("chmin", 2, 4, 10), ("kth", 0, 5, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 3) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n == 0 or rng.random() < 0.5:
                if n:
                    l = rng.randrange(n)
                    r = rng.randrange(l, n)
                    x = rng.randint(0, 4)
                    ops.append(("chmin", l, r, x))
            else:
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                k = rng.randint(1, r - l + 1)
                ops.append(("kth", l, r, k))
        cases.append((n, a, ops))
    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        a = [rng.randint(0, 49999) for _ in range(n)]
        ops = []
        for _ in range(50000):
            if rng.random() < 0.6:
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                x = rng.randint(0, 49999)
                ops.append(("chmin", l, r, x))
            else:
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                k = rng.randint(1, r - l + 1)
                ops.append(("kth", l, r, k))
        cases.append((n, a, ops))
    return cases
