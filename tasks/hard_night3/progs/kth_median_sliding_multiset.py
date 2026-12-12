import random

SPEC = '''
kth_median_sliding_multiset(a, w, k)

Maintain a sliding window of `w` integers over the list `a` and answer, for each left-edge move, the `k`th smallest value in the window.

Signature:
    kth_median_sliding_multiset(a, w, k)

Return value:
    A list of integers. If `len(a) < w`, return `[]`. Otherwise return one integer for each left edge `i` from `0` to `len(a) - w` inclusive: the `k`th smallest value in `a[i:i + w]`, where `1` means the smallest value in the window.

Rules:
    - `a` is a list of integers.
    - `w` is a positive integer with `w <= len(a)` for nonempty output.
    - `k` is a positive integer with `1 <= k <= w`.
    - Values in `a` are between `-10**9` and `10**9` inclusive.
    - The answer is 1-based: `k = 1` asks for the minimum of the window, `k = w` asks for the maximum.
    - Duplicate values count with multiplicity.

Input size limits:
    - `0 <= len(a) <= 200000`
    - `1 <= w <= len(a)`
    - `1 <= k <= w`
    - The solution must handle the largest sizes in about one second.

Worked example:
    a = [1, 2, 3, 4, 5]
    w = 3
    k = 2
    Windows: [1, 2, 3], [2, 3, 4], [3, 4, 5]
    Second-smallest values: 2, 3, 4
    Return: [2, 3, 4]
'''

ENTRY = "kth_median_sliding_multiset"

def brute(a, w, k):
    if w < 1:
        raise ValueError("w must be positive")
    if k < 1 or k > w:
        raise ValueError("k must satisfy 1 <= k <= w")
    if len(a) < w:
        return []
    out = []
    for i in range(len(a) - w + 1):
        out.append(sorted(a[i:i + w])[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([], 1, 1),
        ([5], 1, 1),
        ([5], 2, 1),
        ([3, 1, 2], 3, 2),
        ([7, 7, 7, 7], 4, 2),
        ([0, 10**9, 5], 3, 1),
        ([0, 10**9, 5], 3, 3),
        ([10**9, 0, 10**9], 2, 1),
        ([4, 4, 1, 1], 2, 1),
        ([4, 4, 1, 1], 2, 2),
        ([2, 2, 2, 2, 2], 5, 3),
        ([9], 1, 1),
        ([1, 2, 3, 4, 5], 5, 3),
        ([1, 2, 3, 4, 5], 1, 1),
        ([5, 4, 3, 2, 1], 3, 2),
        ([1, 1, 2, 2, 3, 3], 4, 2),
        ([8, 8, 8, 1, 1, 1], 6, 4),
        ([-5, -1, 0, 10, 100], 5, 3),
        ([-100, -50, -25, 25, 50, 100], 3, 2),
        ([10, 20, 30, 40, 50, 60], 2, 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 8)
        w = rng.randint(1, n)
        k = rng.randint(1, w)
        a = [rng.randint(-20, 20) for _ in range(n)]
        cases.append((a, w, k))
    return cases

def gen_large(rng):
    n = 200000
    a1 = [rng.randint(-10**9, 10**9) for _ in range(n)]
    a2 = [rng.randint(0, 10**9) for _ in range(n)]
    a3 = [rng.randint(-10**9, 10**9) for _ in range(n)]
    return [
        (a1, 5000, 2500),
        (a2, 1000, 1),
        (a3, 5000, 5000),
    ]
