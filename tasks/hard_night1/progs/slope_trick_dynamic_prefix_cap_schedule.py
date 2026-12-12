import random

SPEC = '''
slope_trick_dynamic_prefix_cap_schedule(n, initial, ops)

You are given an integer array `a` of length `n`, initially equal to `initial`.
Maintain the prefix-minimum array `p`, where `p[i] = min(a[0], ..., a[i])`.

Each operation in `ops` is one of:
- `("chmin", l, r, v)`: for every index `i` with `l <= i <= r`, set `a[i] = min(a[i], v)`.
- `("query", l, r)`: append `sum(p[i] for i in [l, r])` to the answer list.

Return a list of integers: the query answers in the order the queries appear.

Limits:
- `0 <= n <= 200000`
- `0 <= len(ops) <= 200000`
- `0 <= initial[i] <= 10**9`
- `0 <= v <= 10**9`
- `0 <= l <= r < n` for every operation
- The solution must handle the largest sizes in about one second.

Worked example:
`n = 5`, `initial = [5, 2, 4, 1, 3]`,
`ops = [("query", 0, 4), ("chmin", 1, 3, 0), ("query", 0, 4)]`.

Initially `p = [5, 2, 2, 1, 1]`, so the first query returns `5 + 2 + 2 + 1 + 1 = 11`.
After `chmin(1, 3, 0)`, `a = [5, 0, 0, 0, 3]`, so `p = [5, 0, 0, 0, 0]`, and the second query returns `5`.
Return `[11, 5]`.
'''

ENTRY = "slope_trick_dynamic_prefix_cap_schedule"


def brute(n, initial, ops):
    a = list(initial)
    out = []
    for op in ops:
        if op[0] == "chmin":
            _, l, r, v = op
            for i in range(l, r + 1):
                if a[i] > v:
                    a[i] = v
        elif op[0] == "query":
            _, l, r = op
            p = []
            m = None
            for i in range(n):
                if m is None or a[i] < m:
                    m = a[i]
                p.append(m)
            out.append(sum(p[l:r + 1]))
        else:
            raise ValueError("unknown op")
    return out


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], [("query", 0, 0)]),
        (1, [7], [("chmin", 0, 0, 3), ("query", 0, 0)]),
        (2, [5, 5], [("query", 0, 1)]),
        (3, [3, 1, 2], [("query", 0, 2)]),
        (3, [3, 1, 2], [("chmin", 0, 2, 10), ("query", 0, 2)]),
        (3, [3, 1, 2], [("chmin", 0, 2, 0), ("query", 0, 2)]),
        (4, [9, 8, 7, 6], [("query", 0, 3)]),
        (4, [9, 8, 7, 6], [("chmin", 1, 2, 100), ("query", 0, 3)]),
        (4, [9, 8, 7, 6], [("chmin", 1, 2, 5), ("query", 0, 3)]),
        (5, [5, 2, 4, 1, 3], [("query", 0, 4), ("chmin", 1, 3, 0), ("query", 0, 4)]),
        (5, [5, 2, 4, 1, 3], [("chmin", 0, 4, 100), ("query", 0, 4)]),
        (5, [5, 2, 4, 1, 3], [("chmin", 0, 4, 0), ("query", 0, 4)]),
        (6, [4, 4, 4, 4, 4, 4], [("query", 0, 5)]),
        (6, [4, 4, 4, 4, 4, 4], [("chmin", 2, 3, 1), ("query", 0, 5)]),
        (6, [4, 4, 4, 4, 4, 4], [("chmin", 2, 3, 1), ("query", 0, 1), ("query", 2, 5)]),
        (7, [1, 2, 3, 4, 5, 6, 7], [("query", 0, 6)]),
        (7, [7, 6, 5, 4, 3, 2, 1], [("query", 0, 6)]),
        (7, [7, 6, 5, 4, 3, 2, 1], [("chmin", 0, 6, 100), ("query", 0, 6)]),
        (7, [7, 6, 5, 4, 3, 2, 1], [("chmin", 0, 6, 0), ("query", 0, 6)]),
        (8, [10, 9, 8, 7, 6, 5, 4, 3], [("chmin", 2, 5, 100), ("query", 0, 7)]),
        (8, [10, 9, 8, 7, 6, 5, 4, 3], [("chmin", 2, 5, 2), ("query", 0, 7)]),
        (9, [3, 1, 2, 1, 2, 1, 2, 1, 2], [("query", 0, 8)]),
        (9, [3, 1, 2, 1, 2, 1, 2, 1, 2], [("chmin", 0, 8, 0), ("query", 0, 8)]),
    ]

    for _ in range(10):
        n = rng.randint(0, 6)
        initial = [rng.randint(0, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 6)
                ops.append(("chmin", l, r, v))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("query", l, r))
        cases.append((n, initial, ops))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        initial = [rng.randint(0, 10 ** 9) for _ in range(n)]
        ops = []
        for _ in range(200000):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 10 ** 9)
                ops.append(("chmin", l, r, v))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("query", l, r))
        cases.append((n, initial, ops))
    return cases
