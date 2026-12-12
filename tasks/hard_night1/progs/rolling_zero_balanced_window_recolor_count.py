SPEC = '''
rolling_zero_balanced_window_recolor_count(a, k)

Given a circular binary array a of length n (each element is 0 or 1) and an integer k, return the minimum number of single-bit recolor operations needed to make the array satisfy the following rules. A recolor operation toggles exactly one bit from 0 to 1 or from 1 to 0. If no final array can satisfy the rules, return -1.

Rules:
- Indices are modulo n.
- Every cyclic consecutive block of length k, starting at any index i in [0, n-1], must have even parity, i.e. an even number of 1s.
- Let m = k + 1. The disjoint windows are the consecutive blocks W_j = a[j*m:(j+1)*m] for j = 0, 1, ..., q-1, where q = floor(n / m). The leftover cyclic segment has length r = n - q*m.
- The leftover segment length r must be odd. The parity of the leftover segment itself is not constrained.
- Every full disjoint window W_j must have odd parity.

Input limits: 0 <= n <= 200, 1 <= k <= n for n >= 1, and for n = 0 return -1. The solution must handle n = 200 and k = 100 in about a second.

Worked example:
rolling_zero_balanced_window_recolor_count([1, 0, 0, 0, 0, 0, 0], 2) == 6
'''

ENTRY = "rolling_zero_balanced_window_recolor_count"


def brute(a, k):
    n = len(a)
    m = k + 1
    best = None
    for mask in range(1 << n):
        b = [(mask >> i) & 1 for i in range(n)]
        ok = True

        for i in range(n):
            s = 0
            for j in range(k):
                s += b[(i + j) % n]
            if s & 1:
                ok = False
                break

        if ok:
            q = n // m
            r = n - q * m
            if r % 2 == 0:
                ok = False
            else:
                for j in range(q):
                    s = 0
                    start = j * m
                    for t in range(m):
                        s += b[start + t]
                    if (s & 1) == 0:
                        ok = False
                        break

        if not ok:
            continue

        dist = 0
        for i in range(n):
            if a[i] != b[i]:
                dist += 1
        if best is None or dist < best:
            best = dist

    return -1 if best is None else best


def gen_small(rng):
    return [
        ([], 1),
        ([0], 1),
        ([1], 1),
        ([0, 0], 1),
        ([1, 1], 1),
        ([1, 0], 1),
        ([0, 1], 2),
        ([0, 0, 0], 1),
        ([1, 1, 1], 1),
        ([0, 0, 0, 0], 1),
        ([0, 0, 0, 0, 0], 2),
        ([1, 0, 0, 0, 0], 2),
        ([1, 0, 0, 0, 0, 0, 0], 2),
        ([0, 0, 0, 0, 0, 0, 0], 2),
        ([1, 1, 1, 1, 1, 1, 1], 2),
        ([1, 0, 1, 0, 1, 0, 1], 2),
        ([0, 1, 0, 1, 0, 1, 0], 2),
        ([0, 0, 1, 0, 0, 1, 0], 2),
        ([1, 1, 0, 1, 1, 0, 1], 2),
        ([0, 0, 0, 0, 0, 0, 0, 0], 3),
        ([0, 0, 0, 0, 0, 0, 0, 0, 0], 3),
        ([1, 0, 1, 0, 1, 0, 1, 0, 1], 3),
        ([0, 1, 0, 1, 0, 1, 0, 1, 0], 3),
        ([1, 1, 0, 0, 1, 1, 0, 0, 1], 3),
        ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 4),
        ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 4),
        ([1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1], 4),
        ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 5),
        ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 5),
        ([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 5),
    ]


def gen_large(rng):
    out = []
    for _ in range(3):
        a = [rng.randint(0, 1) for _ in range(200)]
        out.append((a, 100))
    return out
