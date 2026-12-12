SPEC = '''kth_largest_pair_sliding_window(a, b, w, k)

Given two integer lists a and b of the same length n, and integers w and k. For every start index s in [0, n-w], form the pair list P_s = [(a[s+t], b[s+t]) for t in range(w)]. Order pairs by key (x + y, x, y), comparing lexicographically from largest to smallest. Return a list with one element for each valid window: the kth largest pair in P_s, as a tuple (x, y). If n < w return [].

Rules: a and b have the same length; 0 <= n <= 200000; for n > 0, 1 <= w <= min(n, 5000); 1 <= k <= w; values are integers in [-10^9, 10^9]. Ties are broken by the key order above. The output length is max(0, n - w + 1). The solution must handle the largest inputs in about one second.

Worked example: kth_largest_pair_sliding_window([1, 2, 3], [4, 5, 6], 2, 1) returns [(2, 5), (3, 6)].'''

ENTRY = "kth_largest_pair_sliding_window"

def brute(a, b, w, k):
    n = len(a)
    if n < w:
        return []
    out = []
    for s in range(0, n - w + 1):
        pairs = [(a[s + t], b[s + t]) for t in range(w)]
        pairs.sort(key=lambda p: (p[0] + p[1], p[0], p[1]), reverse=True)
        out.append(pairs[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], [], 1, 1),
        ([7], [9], 1, 1),
        ([7], [9], 2, 1),
        ([1, 2, 3], [4, 5, 6], 2, 1),
        ([1, 2, 3], [4, 5, 6], 2, 2),
        ([5, 5, 5], [1, 2, 3], 2, 1),
        ([-10**9, 10**9], [10**9, -10**9], 2, 1),
        ([3, 1, 2], [2, 3, 1], 3, 2),
        ([0, 0, 0, 0], [0, 0, 0, 0], 2, 1),
        ([2, 2, 2], [2, 2, 2], 3, 3),
        ([1, 1, 1, 1], [4, 4, 4, 4], 2, 2),
        ([9, 8, 7, 6], [1, 2, 3, 4], 4, 1),
        ([4, 3, 2, 1], [1, 2, 3, 4], 2, 1),
        ([10, 20, 30], [30, 20, 10], 3, 2),
    ]
    for _ in range(18):
        n = rng.randint(0, 7)
        if n == 0:
            w = 1
            k = 1
        else:
            w = rng.randint(1, min(4, n))
            k = rng.randint(1, w)
        a = [rng.randint(-6, 6) for _ in range(n)]
        b = [rng.randint(-6, 6) for _ in range(n)]
        cases.append((a, b, w, k))
    return cases

def gen_large(rng):
    n1, w1, k1 = 200000, 1000, 10
    n2, w2, k2 = 200000, 2000, 100
    n3, w3, k3 = 180000, 500, 1
    return [
        (
            [rng.randint(-10**9, 10**9) for _ in range(n1)],
            [rng.randint(-10**9, 10**9) for _ in range(n1)],
            w1,
            k1,
        ),
        (
            [rng.randint(-10**9, 10**9) for _ in range(n2)],
            [rng.randint(-10**9, 10**9) for _ in range(n2)],
            w2,
            k2,
        ),
        (
            [rng.randint(-10**9, 10**9) for _ in range(n3)],
            [rng.randint(-10**9, 10**9) for _ in range(n3)],
            w3,
            k3,
        ),
    ]
