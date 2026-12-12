import random

SPEC = '''
cdq_range_xor_dominance_batch(a, queries)

Given a list `a` of nonnegative integers and a list `queries` of tuples `(l, r, k, t)`, return a list of integers, one answer per query.

Definitions:
- Let `U = sorted(set(a))`. The 1-based xor rank of `x` is `1 + index of x in U`.
- `x` dominates `t` iff `(x & t) == t`.
- For query `(l, r, k, t)`, consider indices `i` with `l <= i <= r`. If `l > r`, or `l >= len(a)`, or `r < 0`, the range is empty. Otherwise consider `i` from `l` to `r` inclusive.
- The answer is the number of considered elements `x = a[i]` such that either `rank(x) <= k` or `x` dominates `t`.

Input limits:
- `0 <= len(a) <= 40000`
- `0 <= len(queries) <= 40000`
- all values in `a` are `< 2**24`
- `0 <= k <= len(a)`
- `0 <= t < 2**24`
- `l` and `r` are integers; empty ranges are allowed.

Return exactly a list of integers, one per query, in query order.

Worked example:
`a = [3, 6, 12]`, `queries = [(0, 2, 2, 6), (0, 2, 3, 6)]`
returns `[2, 3]`.
'''

ENTRY = "cdq_range_xor_dominance_batch"


def brute(a, queries):
    rank = {}
    for i, x in enumerate(sorted(set(a), start=1)):
        rank[x] = i

    answers = []
    n = len(a)
    for q in queries:
        l, r, k, t = q
        count = 0
        if l <= r and r >= 0 and l < n:
            for i in range(l, r + 1):
                x = a[i]
                if rank[x] <= k or ((x & t) == t):
                    count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    manual = [
        ([], [(0, -1, 1, 3)]),
        ([], [(0, 0, 2, 7)]),
        ([0], [(0, 0, 1, 0)]),
        ([0], [(0, 0, 0, 1)]),
        ([7], [(0, 0, 1, 3)]),
        ([7], [(0, 0, 0, 4)]),
        ([6], [(0, 0, 1, 3)]),
        ([6], [(0, 0, 0, 3)]),
        ([12], [(0, 0, 1, 8)]),
        ([12], [(0, 0, 0, 8)]),
        ([12], [(0, 0, 0, 4)]),
        ([5, 5, 3], [(0, 2, 1, 0)]),
        ([1, 2, 4, 8], [(0, 3, 2, 0)]),
        ([1, 2, 4, 8], [(0, 3, 4, 0)]),
        ([1, 2, 4, 8], [(0, 3, 0, 0)]),
        ([1, 2, 4, 8], [(0, 3, 0, 15)]),
        ([15], [(0, 0, 1, 15)]),
        ([15], [(0, 0, 0, 15)]),
        ([10], [(0, 0, 0, 6)]),
        ([10], [(0, 0, 0, 2)]),
        ([10], [(0, 0, 0, 8)]),
        ([10], [(0, 0, 0, 12)]),
        ([3, 6, 12], [(0, 2, 2, 6)]),
        ([3, 6, 12], [(0, 2, 3, 6)]),
        ([9, 6], [(0, 1, 1, 1)]),
    ]
    out = list(manual)
    while len(out) < 45:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        nq = rng.randint(0, 5)
        queries = []
        for _ in range(nq):
            if n == 0:
                l, r = rng.randint(-1, 1), rng.randint(-1, 1)
                if l <= r and r >= 0 and l < n:
                    l, r = 0, -1
            else:
                if rng.random() < 0.2:
                    l, r = n, n - 1
                else:
                    l = rng.randint(0, n - 1)
                    r = rng.randint(0, n - 1)
                    if l > r:
                        l, r = r, l
            k = rng.randint(0, 4)
            t = rng.randint(0, 15)
            queries.append((l, r, k, t))
        out.append((a, queries))
    return out


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 40000
        a = [rng.getrandbits(24) for _ in range(n)]
        queries = []
        for _ in range(40000):
            l = rng.randint(0, n - 1)
            r = rng.randint(0, n - 1)
            if l > r:
                l, r = r, l
            k = rng.randint(0, n)
            t = rng.getrandbits(24)
            queries.append((l, r, k, t))
        tuples.append((a, queries))
    return tuples
