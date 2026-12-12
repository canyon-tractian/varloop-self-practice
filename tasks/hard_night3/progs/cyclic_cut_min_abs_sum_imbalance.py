import random

SPEC = '''
cyclic_cut_min_abs_sum_imbalance(a, p)

Given a cyclic integer array a of length n and a preferred cut index p (0 <= p < n when n > 0), choose a second cut index q (0 <= q < n, q != p) to minimize the absolute difference between the sums of the two arcs between p and q on the cycle.

For cut indices p and q, the forward arc from p to q contains indices p, p+1, ..., q-1 modulo n, and the other arc contains q, q+1, ..., p-1 modulo n. Let S1 be the sum of the forward arc from p to q and S2 be the sum of the remaining arc. The imbalance is abs(S1 - S2). Return the minimum possible imbalance as an integer.

Rules:
- If n <= 1, return 0.
- p is always a valid index when n > 0.
- q must differ from p.
- Return only the minimal absolute imbalance, not q.
- Input size limits: 0 <= n <= 200000; each |a[i]| <= 10^9; p is valid.
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3, 4], p = 0
Possible imbalances: q=1 -> 8, q=2 -> 4, q=3 -> 2.
Return 2.
'''

ENTRY = "cyclic_cut_min_abs_sum_imbalance"

def brute(a, p):
    n = len(a)
    if n <= 1:
        return 0
    total = sum(a)
    best = None
    for q in range(n):
        if q == p:
            continue
        s1 = 0
        idx = p
        steps = (q - p) % n
        for _ in range(steps):
            s1 += a[idx]
            idx = (idx + 1) % n
        s2 = total - s1
        val = abs(s1 - s2)
        if best is None or val < best:
            best = val
    return best

def gen_small(rng):
    cases = [
        ([], 0),
        ([7], 0),
        ([1, 2], 0),
        ([1, 2], 1),
        ([5, 5], 0),
        ([1, 2, 3], 0),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3, 4], 0),
        ([1, 2, 3, 4], 2),
        ([10, -10, 0, 0], 0),
        ([10**9, -10**9, 0], 0),
        ([100, -1, 100, -1], 0),
        ([1, 1, 1, 1, 1], 2),
        ([3, 1, 4, 1, 5, 9], 3),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 7)
        a = [rng.randint(-20, 20) for _ in range(n)]
        p = rng.randrange(n) if n > 0 else 0
        cases.append((a, p))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        p = rng.randrange(n)
        cases.append((a, p))
    return cases
