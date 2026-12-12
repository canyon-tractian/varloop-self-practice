import random
import math

SPEC = '''
sliding_gcd_xor_rank_median(a, w, queries)

You are given a list `a` of nonnegative integers, an integer `w`, and a list of queries.
For each query `(start, mode, k)`, consider the contiguous window `a[start:start + w]`.
Compute the window gcd key `g = gcd(window)` and the window xor key `x = xor(window)`.
The window is eligible only when `g == 1` and `x == 0`.
If it is not eligible, the answer for that query is `None`.
If it is eligible, sort the window as `s`.
- If `mode == "rank"`, return `s[k - 1]` for `1 <= k <= w`.
- If `mode == "median"`, return the lower median: `s[w // 2]` when `w` is odd, otherwise `s[w // 2 - 1]`.
- `k` is ignored for `"median"` queries.

Return a list containing one answer per query, in query order.

Input limits: `1 <= len(a) <= 150000`, `1 <= w <= 700`, `0 <= start <= len(a) - w`, `1 <= len(queries) <= 50000`, `0 <= a[i] <= 10**9`, and `1 <= k <= w` for rank queries. The solution must handle the largest sizes in about a second.

Worked example:
sliding_gcd_xor_rank_median([1, 2, 3, 9], 3, [(0, "rank", 2), (0, "median", 0), (0, "rank", 3), (1, "rank", 1)])
== [2, 2, 3, None]
'''

ENTRY = "sliding_gcd_xor_rank_median"


def brute(a, w, queries):
    n = len(a)
    answers = []
    for query in queries:
        start, mode, k = query
        window = a[start:start + w]
        g = 0
        for value in window:
            g = math.gcd(g, value)
        x = 0
        for value in window:
            x ^= value
        if g != 1 or x != 0:
            answers.append(None)
            continue
        s = sorted(window)
        if mode == "rank":
            answers.append(s[k - 1])
        elif mode == "median":
            if w % 2 == 1:
                answers.append(s[w // 2])
            else:
                answers.append(s[w // 2 - 1])
        else:
            raise ValueError("unknown mode")
    return answers


def gen_small(rng):
    base = [
        ([1, 2, 3], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([1, 2, 3, 9], 3, [(0, "rank", 2), (0, "median", 0), (0, "rank", 3), (1, "rank", 1)]),
        ([1, 1], 2, [(0, "rank", 1), (0, "rank", 2), (0, "median", 0)]),
        ([2, 2, 3], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([3, 3, 3], 3, [(0, "rank", 1), (0, "median", 0)]),
        ([0, 5, 5], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([0, 1, 1], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([2, 3, 1], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([6, 3, 5], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([8, 9, 1], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([1, 4, 5], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([2, 7, 5], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([3, 6, 5], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([1, 2, 4, 7], 4, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "rank", 4), (0, "median", 0)]),
        ([1, 2, 4, 7, 0], 5, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "rank", 4), (0, "rank", 5), (0, "median", 0)]),
        ([5, 5, 5, 5], 4, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "rank", 4), (0, "median", 0)]),
        ([1, 1, 2, 2], 4, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "rank", 4), (0, "median", 0)]),
        ([1, 3, 2, 0], 4, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "rank", 4), (0, "median", 0)]),
        ([8, 4, 12], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([6, 10, 15], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([1], 1, [(0, "rank", 1)]),
        ([7, 7, 7, 7, 7], 5, [(0, "rank", 3), (0, "median", 0)]),
        ([0, 0, 1], 3, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "median", 0)]),
        ([2, 3, 1, 0], 4, [(0, "rank", 1), (0, "rank", 2), (0, "rank", 3), (0, "rank", 4), (0, "median", 0)]),
    ]
    out = list(base)
    while len(out) < 25:
        n = rng.randint(1, 8)
        w = rng.randint(1, n)
        a = [rng.randint(0, 7) for _ in range(n)]
        qn = rng.randint(1, 4)
        queries = []
        for _ in range(qn):
            start = rng.randint(0, n - w)
            mode = rng.choice(["rank", "median"])
            k = rng.randint(1, w) if mode == "rank" else 0
            queries.append((start, mode, k))
        out.append((a, w, queries))
    return out


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 150000
        w = 700
        a = [rng.randint(0, 10 ** 9) for _ in range(n)]
        qn = 50000
        queries = []
        for _ in range(qn):
            start = rng.randint(0, n - w)
            mode = rng.choice(["rank", "median"])
            k = rng.randint(1, w) if mode == "rank" else 0
            queries.append((start, mode, k))
        out.append((a, w, queries))
    return out
