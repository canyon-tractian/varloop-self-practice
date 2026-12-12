import random

SPEC = '''
kth_clash_free_interval_cover_budget(intervals, k, forbidden_parity, M)

You are given n weighted integer intervals. Each interval is a tuple
(l, r, w, p), where 0 <= l <= r <= M, w is a positive integer weight, and p is
an integer parity class in {0, 1}. You are also given k in {1, 2, 3}, a
forbidden parity f in {0, 1}, and an integer M.

Choose a subset S of intervals such that:
1. No selected interval has p == f.
2. For every integer point x with 0 <= x <= M, the number c(x) of selected
   intervals containing x satisfies c(x) >= k.
3. For every integer point x with 0 <= x <= M, c(x) % 2 != f.

Return the minimum total weight of such an S, or -1 if no subset exists.

Input size limits: n <= 2000, 0 <= M <= 100000, k in {1, 2, 3},
1 <= w <= 10^9. The three large test cases must be solved in about one
second total.

Worked example:
intervals = [(0, 2, 3, 1), (0, 2, 4, 1), (0, 2, 5, 1)]
k = 2
forbidden_parity = 0
M = 2

All three intervals cover every integer point 0, 1, 2. Selecting all three
gives c(x) = 3 at every point, which is >= 2 and has parity 1 != 0. Selecting
fewer than three intervals gives c(x) < 2 or c(x) = 2 with parity 0 == f.
Thus the answer is 3 + 4 + 5 = 12.
'''

ENTRY = "kth_clash_free_interval_cover_budget"


def brute(intervals, k, forbidden_parity, M):
    cand = [iv for iv in intervals if iv[3] != forbidden_parity]
    best = None
    for mask in range(1, 1 << len(cand)):
        total = 0
        for i in range(len(cand)):
            if (mask >> i) & 1:
                total += cand[i][2]
        if best is not None and total >= best:
            continue
        ok = True
        for x in range(0, M + 1):
            c = 0
            for i in range(len(cand)):
                if (mask >> i) & 1:
                    l, r, w, p = cand[i]
                    if l <= x <= r:
                        c += 1
            if c < k:
                ok = False
                break
            if c % 2 == forbidden_parity:
                ok = False
                break
        if ok and (best is None or total < best):
            best = total
    return -1 if best is None else best


def gen_small(rng):
    small = [
        ([], 1, 0, 0),
        ([(0, 0, 5, 0)], 1, 0, 0),
        ([(0, 0, 5, 0)], 1, 1, 0),
        ([(0, 2, 3, 0)], 2, 0, 2),
        ([(0, 2, 3, 0), (0, 2, 4, 0)], 2, 0, 2),
        ([(0, 2, 3, 0), (0, 2, 4, 0), (0, 2, 5, 0)], 2, 0, 2),
        ([(0, 2, 3, 0), (0, 2, 4, 0), (0, 2, 5, 0)], 2, 1, 2),
        ([(0, 2, 3, 0), (0, 2, 4, 0), (0, 2, 5, 0), (0, 2, 6, 0)], 2, 1, 2),
        ([(1, 1, 7, 0)], 1, 0, 2),
        ([(0, 1, 7, 0), (1, 2, 8, 0)], 1, 0, 2),
        ([(0, 1, 7, 0), (1, 2, 8, 0), (0, 2, 9, 0)], 1, 0, 2),
        ([(0, 0, 10, 1), (0, 0, 20, 1)], 2, 0, 0),
        ([(0, 0, 10, 1), (0, 0, 20, 1), (0, 0, 30, 1)], 2, 0, 0),
        ([(0, 0, 10, 1), (0, 0, 20, 1), (0, 0, 30, 1), (0, 0, 40, 1)], 2, 1, 0),
        ([(0, 1, 1, 0), (0, 1, 1, 0), (0, 1, 1, 0)], 3, 0, 1),
        ([(0, 1, 1, 0), (0, 1, 1, 0), (0, 1, 1, 0)], 3, 1, 1),
        ([(0, 1, 1, 0), (0, 1, 1, 0), (0, 1, 1, 0), (0, 1, 1, 0)], 3, 1, 1),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 0, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 0, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 1, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 1, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 1, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 0, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 0, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 0, 2),
        ([(0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0), (0, 2, 1, 0)], 3, 1, 2),
    ]
    for _ in range(15):
        M = rng.randint(0, 4)
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, M)
            r = rng.randint(l, M)
            w = rng.randint(1, 9)
            p = rng.randint(0, 1)
            intervals.append((l, r, w, p))
        k = rng.randint(1, 3)
        f = rng.randint(0, 1)
        small.append((intervals, k, f, M))
    return small


def gen_large(rng):
    cases = []
    for idx in range(3):
        M = 100000
        k = 1 + (idx % 3)
        f = idx % 2
        intervals = []
        need = k + (1 if k % 2 == f else 0)
        for _ in range(need):
            intervals.append((0, M, 1, 1 - f))
        while len(intervals) < 2000:
            l = rng.randint(0, M)
            r = rng.randint(l, M)
            w = rng.randint(1, 10 ** 9)
            p = rng.randint(0, 1)
            intervals.append((l, r, w, p))
        cases.append((intervals, k, f, M))
    return cases
