import random

SPEC = '''
monotone_deque_xor_window_median(a, k, t)

Given a list `a` of nonnegative integers, a window size `k`, and a nonnegative threshold `t`, consider every contiguous window `a[i:i+k]` with `0 <= i <= len(a)-k`.

For each window, compute its xor-median: an element `m` of the window that minimizes
    sum(x ^ m for x in window).
If several elements attain the same minimal sum, choose the smaller integer `m`.

For that chosen `m`, compute the bounded-xor-rank:
    r = count(x in window such that (x ^ m) <= t).

Return a list, one entry per window in left-to-right order, where each entry is a two-element list `[m, r]`.

Rules:
- `a` may be empty; if `k < 1` or `k > len(a)`, return `[]`.
- `0 <= a[i] < 2**30`.
- `0 <= t <= 2**31 - 1`.
- Return only plain Python literals.
- The solution must handle `len(a) <= 30000`, `1 <= k <= len(a)`, and `t` up to `2**31 - 1` in about one second.

Worked example:
    a = [1, 2, 3], k = 2, t = 1
    windows are [1, 2] and [2, 3].
    For [1, 2], both m=1 and m=2 give sum 3; tie is broken by m=1.
        r = count(x such that (x ^ 1) <= 1) = 1.
    For [2, 3], both m=2 and m=3 give sum 1; tie is broken by m=2.
        r = count(x such that (x ^ 2) <= 1) = 2.
    Return [[1, 1], [2, 2]].
'''

ENTRY = "monotone_deque_xor_window_median"

def brute(a, k, t):
    n = len(a)
    if k < 1 or k > n:
        return []
    out = []
    for i in range(0, n - k + 1):
        w = a[i:i + k]
        best_m = None
        best_sum = None
        for m in w:
            s = 0
            for x in w:
                s += x ^ m
            if best_sum is None or s < best_sum or (s == best_sum and m < best_m):
                best_sum = s
                best_m = m
        r = 0
        for x in w:
            if (x ^ best_m) <= t:
                r += 1
        out.append([best_m, r])
    return out

def gen_small(rng):
    cases = [
        ([], 1, 0),
        ([5], 1, 0),
        ([5], 2, 0),
        ([1, 2, 3], 2, 0),
        ([7, 7, 7], 3, 10),
        ([0, 1, 2, 3], 2, 1),
        ([2**30 - 1, 0], 2, 2**30 - 1),
        ([5, 5, 9], 3, 3),
        ([4, 4, 4, 4], 4, 0),
        ([1, 2, 3, 4, 5], 3, 2),
        ([8, 8, 8, 8, 8], 5, 7),
        ([10, 20, 30, 40], 2, 15),
        ([1, 2, 3, 4, 5, 6], 4, 5),
        ([100, 200, 300], 2, 50),
        ([0, 0, 0, 0, 0], 5, 0),
        ([9, 9, 1, 1], 2, 8),
        ([3, 1, 2], 3, 1),
        ([6, 6, 6, 6], 2, 5),
        ([2, 4, 6, 8], 2, 3),
        ([15, 1, 2, 3, 4], 5, 14),
        ([0, 1, 0, 1, 0], 3, 1),
        ([2, 3, 4, 5, 6, 7], 3, 4),
        ([5, 1, 5, 1], 2, 4),
        ([3, 3, 2, 2, 1], 4, 2),
        ([9, 8, 7, 6, 5, 4], 6, 9),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        a = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(1, max(1, n))
        t = rng.randint(0, 20)
        cases.append((a, k, t))
    return cases

def gen_large(rng):
    return [
        ([rng.randint(0, 2**30 - 1) for _ in range(30000)], 1000, 777),
        ([rng.randint(0, 2**30 - 1) for _ in range(28000)], 1200, 123456),
        ([rng.randint(0, 2**30 - 1) for _ in range(30000)], 1500, 2**31 - 1),
    ]
