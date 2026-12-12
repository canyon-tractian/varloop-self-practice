import random

SPEC = '''
prefix_suffix_xor_window_rank_batch(a, w, queries)

You are given a binary array `a` of length `n`, where every element is 0 or 1.
`w` is the fixed window length, with `1 <= w <= 20`.
`queries` is a list of `(l, k)` pairs. `l` is a 0-based start index of a length-`w` window `a[l:l+w]`; `k` is a 1-based rank.

For a window `b = a[l:l+w]`, consider every pair of indices `(i, j)` such that `0 <= i < j < w`.
Let `P` be the integer whose binary representation is the prefix `b[0:i+1]`, with `b[0]` as the most significant bit.
Let `S` be the integer whose binary representation is the suffix `b[j:w]`, with `b[j]` as the most significant bit.
Compute `x = P ^ S`.
Collect all such `x` values.

Return a list of integers, one for each query, in the same order:
- if `l` is invalid, or `k < 1`, or there are no valid pairs, or `k` is larger than the number of collected values, return `-1`;
- otherwise return the `k`-th smallest collected value, using 1-based rank.

Input limits: `n` up to 500000, `len(queries)` up to 500000, `w` up to 20, and `k` up to 10^9.
A correct solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 0, 1, 1]`, `w = 3`, `queries = [(0, 1), (0, 2), (0, 3), (1, 1)]`
returns `[0, 0, 3, 0]`.
For window `[1, 0, 1]`, the collected values are `[0, 0, 3]`; for window `[0, 1, 1]`, they are `[3, 1, 0]`, whose sorted order is `[0, 1, 3]`.
'''

ENTRY = "prefix_suffix_xor_window_rank_batch"


def brute(a, w, queries):
    out = []
    for item in queries:
        l, k = item
        if not isinstance(k, int) or isinstance(k, bool):
            out.append(-1)
            continue
        if w < 1 or l < 0 or l + w > len(a):
            out.append(-1)
            continue
        b = a[l:l + w]
        vals = []
        for i in range(w):
            for j in range(i + 1, w):
                p = 0
                for bit in b[:i + 1]:
                    p = (p << 1) | bit
                s = 0
                for bit in b[j:]:
                    s = (s << 1) | bit
                vals.append(p ^ s)
        if k < 1 or k > len(vals):
            out.append(-1)
            continue
        vals.sort()
        out.append(vals[k - 1])
    return out


def gen_small(rng):
    cases = [
        ([], 1, []),
        ([0], 1, [(0, 1)]),
        ([1], 1, [(0, 1)]),
        ([0, 1], 2, [(0, 1)]),
        ([1, 0], 2, [(0, 1)]),
        ([1, 1], 2, [(0, 1)]),
        ([0, 0], 2, [(0, 1)]),
        ([1, 0, 1], 3, [(0, 1), (0, 2), (0, 3)]),
        ([0, 1, 1], 3, [(0, 1), (0, 2), (0, 3)]),
        ([0, 1], 2, [(0, 2)]),
        ([0, 1], 2, [(0, 0)]),
        ([0, 1], 2, [(1, 1)]),
        ([0, 0, 0, 0], 3, [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([1, 1, 1, 1], 3, [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ([1, 0, 0, 1], 4, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7)]),
        ([1, 0, 1, 0, 1], 5, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9), (0, 10)]),
        ([0, 1, 0, 1, 0], 5, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9), (0, 10)]),
        ([1, 1, 0, 0], 4, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]),
        ([0, 1, 1, 0], 4, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]),
        ([1, 0, 1, 1, 0, 1], 6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9), (0, 10), (0, 11), (0, 12), (0, 13), (0, 14), (0, 15)]),
        ([0, 0, 1, 1, 0, 0], 6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9), (0, 10), (0, 11), (0, 12), (0, 13), (0, 14), (0, 15)]),
        ([1, 1, 1, 1, 1, 1, 1, 1], 8, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9), (0, 10), (0, 11), (0, 12), (0, 13), (0, 14), (0, 15), (0, 16), (0, 17), (0, 18), (0, 19), (0, 20), (0, 21), (0, 22), (0, 23), (0, 24), (0, 25), (0, 26), (0, 27), (0, 28), (0, 29), (0, 30), (0, 31), (0, 32), (0, 33), (0, 34), (0, 35), (0, 36), (0, 37), (0, 38), (0, 39), (0, 40), (0, 41), (0, 42), (0, 43), (0, 44), (0, 45), (0, 46), (0, 47), (0, 48), (0, 49), (0, 50), (0, 51), (0, 52), (0, 53), (0, 54), (0, 55), (0, 56), (0, 57), (0, 58), (0, 59), (0, 60), (0, 61), (0, 62), (0, 63), (0, 64), (0, 65), (0, 66), (0, 67), (0, 68), (0, 69), (0, 70), (0, 71), (0, 72), (0, 73), (0, 74), (0, 75), (0, 76), (0, 77), (0, 78), (0, 79), (0, 80), (0, 81), (0, 82), (0, 83), (0, 84), (0, 85), (0, 86), (0, 87), (0, 88), (0, 89), (0, 90), (0, 91), (0, 92), (0, 93), (0, 94), (0, 95), (0, 96), (0, 97), (0, 98), (0, 99), (0, 100)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        w = rng.randint(1, 4)
        a = [rng.randint(0, 1) for _ in range(n)]
        q = rng.randint(0, 5)
        queries = []
        for _ in range(q):
            if n >= w:
                l = rng.randint(0, n - w)
            else:
                l = rng.randint(0, n)
            k = rng.randint(0, 10)
            queries.append((l, k))
        cases.append((a, w, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 500000
        w = 20
        a = [rng.randint(0, 1) for _ in range(n)]
        q = 500000
        max_pairs = w * (w - 1) // 2
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - w)
            k = rng.randint(1, max_pairs)
            queries.append((l, k))
        cases.append((a, w, queries))
    return cases
