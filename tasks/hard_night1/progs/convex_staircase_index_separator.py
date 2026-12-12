SPEC = '''
convex_staircase_index_separator(a, c) -> int

Input:
  a: list of n integers, 0 <= n <= 400. It is convex piecewise-linear:
     for every 1 <= i <= n-2, a[i-1] - 2*a[i] + a[i+1] >= 0.
  c: list of n-1 nonnegative integers. c[b-1] is the cost of placing a separator
     at boundary b, where boundary b is between a[b-1] and a[b], for 1 <= b <= n-1.

Definitions:
  suffix_min(j) = min(a[j:]) for 0 <= j < n.
  For a boundary b in 1..n-1, a suffix-minimum jump occurs at b iff
     suffix_min(b-1) != suffix_min(b).

A separator set S is a subset of {1, ..., n-1}. It is valid iff every boundary
with a suffix-minimum jump is in S.

Given a valid S, split the array at S into nonempty segments. For a segment
[l, r] inclusive, its penalty is max(a[l:r+1]) - min(a[l:r+1]).
The cost of S is:
  sum_{b in S} c[b-1] + sum_{segments [l,r]} (max(a[l:r+1]) - min(a[l:r+1])).

Return the minimum cost over all valid separator sets S as a Python int.
If n <= 1, return 0.

Limits: n up to 400; integer values may be negative; c values are nonnegative.
The solution must handle the largest sizes in about a second.

Worked example:
  a = [5, 3, 2, 3, 5]
  c = [100, 100, 1, 1]
  suffix_min = [2, 2, 2, 3, 5]
  jumps occur at boundaries 3 and 4, so S must contain {3, 4}.
  The best choice is S = {3, 4}: separator cost 1 + 1 = 2,
  segment penalties are 3 for [5, 3, 2] and 0 for [3] and [5],
  total cost = 5.
  Return 5.
'''

ENTRY = "convex_staircase_index_separator"


def brute(a, c):
    n = len(a)
    if n <= 1:
        return 0
    suffix = [min(a[j:]) for j in range(n)]
    forced = {b for b in range(1, n) if suffix[b - 1] != suffix[b]}
    optional = [b for b in range(1, n) if b not in forced]
    best = None
    for mask in range(1 << len(optional)):
        S = set(forced)
        for idx in range(len(optional)):
            if (mask >> idx) & 1:
                S.add(optional[idx])
        cost = sum(c[b - 1] for b in S)
        start = 0
        for b in sorted(S):
            seg = a[start:b]
            cost += max(seg) - min(seg)
            start = b
        seg = a[start:n]
        cost += max(seg) - min(seg)
        if best is None or cost < best:
            best = cost
    return best


def gen_small(rng):
    def make_convex(n):
        if n == 0:
            return []
        if n == 1:
            return [rng.randint(-20, 20)]
        slope = rng.randint(-20, 20)
        a = [rng.randint(-100, 100)]
        for i in range(1, n):
            if i >= 2:
                slope += rng.randint(0, 5)
            a.append(a[-1] + slope)
        return a

    cases = [
        ([], []),
        ([0], []),
        ([7], []),
        ([3, 1, 3], [10, 0]),
        ([2, 2, 2], [1, 1]),
        ([5, 4, 3, 2, 1], [1, 1, 1, 1]),
        ([1, 2, 4, 7, 11], [3, 2, 1, 0]),
        ([0, -5, -9, -10, -9, -5, 0], [1, 1, 1, 1, 1, 1]),
        ([4, 1, 1, 1, 4], [2, 2, 2, 2]),
        ([5, 3, 2, 3, 5], [100, 100, 1, 1]),
        ([1, 1, 2, 3, 6], [5, 5, 5, 5]),
        ([8, 6, 4, 4, 6, 8], [1, 1, 1, 1, 1]),
        ([0, -1, -2, -3, -4], [1, 1, 1, 1]),
        ([5, 4, 3, 2, 1, 0], [0, 0, 0, 0, 0]),
        ([0, 1, 2, 3, 4, 5], [0, 0, 0, 0, 0]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0]),
        ([0, -2, -4, -6, -8], [1, 1, 1, 1]),
        ([0, -1, 0, 1, 2], [1, 1, 1, 1]),
        ([0, -3, -3, -3, 0], [1, 1, 1, 1]),
        ([0, -2, -1, 0, 1], [1, 1, 1, 1]),
        ([0, -1, -1, -1, 0], [1, 1, 1, 1]),
        ([0, -4, -2, 0, 2], [1, 1, 1, 1]),
        ([0, -2, -2, -2, -2], [1, 1, 1, 1]),
        ([0, -1, -2, -2, -2], [1, 1, 1, 1]),
        ([0, -1, -2, -3, -3], [1, 1, 1, 1]),
        ([0, -1, -2, -3, -4, -4], [1, 1, 1, 1, 1]),
        ([0, -1, -2, -3, -4, -5], [1, 1, 1, 1, 1]),
        ([0, -1, -2, -3, -4, -5, -6], [1, 1, 1, 1, 1, 1]),
        ([0, -1, -2, -3, -4, -5, -6, -7], [1, 1, 1, 1, 1, 1, 1]),
        ([3, 2, 2, 1, 1, 0], [4, 4, 4, 4, 4]),
    ]
    for _ in range(35):
        n = rng.randint(0, 7)
        a = make_convex(n)
        c = [rng.randint(0, 20) for _ in range(max(0, n - 1))]
        cases.append((a, c))
    return cases


def gen_large(rng):
    def make_convex(n):
        slope = rng.randint(-50, 50)
        a = [rng.randint(-1000, 1000)]
        for i in range(1, n):
            if i >= 2:
                slope += rng.randint(0, 4)
            a.append(a[-1] + slope)
        return a

    cases = []
    for _ in range(3):
        n = 400
        a = make_convex(n)
        c = [rng.randint(0, 10) for _ in range(n - 1)]
        cases.append((a, c))
    return cases
