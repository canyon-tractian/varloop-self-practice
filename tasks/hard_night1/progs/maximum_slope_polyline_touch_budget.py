import random

SPEC = '''
maximum_slope_polyline_touch_budget(lo, hi, budget, touch)

Given n lower bounds `lo`, n upper bounds `hi`, an integer `budget`, and n boolean `touch` flags, construct the lexicographically maximal monotone-slope sequence.

Inputs:
- `lo`: list of n integers, with `lo[i] <= hi[i]` for every i.
- `hi`: list of n integers.
- `budget`: integer 0 <= budget <= n.
- `touch`: list of n booleans.

Output:
- A list `s` of n integers, one slope per segment, or `None` if no feasible sequence exists.
- `lo[i] <= s[i] <= hi[i]` for every i.
- `s[0] <= s[1] <= ... <= s[n-1]`.
- A "touch" at index i means `s[i] == lo[i]`.
- If `touch[i]` is False, index i may not be a touch, so `s[i] > lo[i]`.
- If `touch[i]` is True, index i may be a touch.
- The total number of touches over all indices must be at most `budget`.
- Among all feasible sequences, return the lexicographically maximal one: compare two sequences element by element from left to right; the sequence with the larger first differing element is larger.

Input size limits:
- 0 <= n <= 2000.
- `lo[i]`, `hi[i]` are integers within a 64-bit range.
- `0 <= budget <= n`.
- The solution must handle the largest sizes in about one second.

Worked example:
`maximum_slope_polyline_touch_budget([1, 2, 2], [3, 4, 5], 1, [True, False, True])`
returns `[3, 3, 3]`.
'''

ENTRY = "maximum_slope_polyline_touch_budget"


def brute(lo, hi, budget, touch):
    n = len(lo)
    s = []
    best = None

    def rec(i, prev, touches):
        nonlocal best
        if i == n:
            seq = tuple(s)
            if touches <= budget:
                if best is None or seq > best:
                    best = seq
            return
        for v in range(lo[i], hi[i] + 1):
            if v < prev:
                continue
            is_touch = (v == lo[i])
            if not touch[i] and is_touch:
                continue
            new_touches = touches + (1 if is_touch else 0)
            if new_touches > budget:
                continue
            s.append(v)
            rec(i + 1, v, new_touches)
            s.pop()

    rec(0, -10**18, 0)
    if best is None:
        return None
    return list(best)


def gen_small(rng):
    cases = [
        ([], [], 0, []),
        ([3], [3], 1, [True]),
        ([3], [5], 0, [False]),
        ([3], [5], 1, [True]),
        ([2], [2], 0, [False]),
        ([2], [2], 1, [True]),
        ([1, 2], [2, 3], 1, [True, False]),
        ([0, 0], [1, 1], 1, [True, True]),
        ([-5, -5], [5, 5], 2, [True, True]),
        ([1, 2], [3, 4], 0, [False, False]),
        ([1, 2, 2], [3, 4, 5], 1, [True, False, True]),
        ([1, 1, 1], [2, 2, 2], 2, [True, True, False]),
        ([0, 1, 2], [2, 2, 2], 0, [False, False, False]),
        ([1, 1], [1, 2], 1, [True, True]),
        ([4], [4], 0, [True]),
        ([4], [4], 1, [True]),
        ([1, 3], [2, 3], 1, [False, True]),
        ([2, 2, 2], [2, 3, 3], 1, [True, True, True]),
    ]
    while len(cases) < 35:
        n = rng.randint(1, 5)
        lo = []
        hi = []
        for _ in range(n):
            a = rng.randint(0, 3)
            b = rng.randint(a, 3)
            lo.append(a)
            hi.append(b)
        budget = rng.randint(0, n)
        touch = [rng.random() < 0.5 for _ in range(n)]
        cases.append((lo, hi, budget, touch))
    return cases


def gen_large(rng):
    n = 2000
    cases = [
        ([0] * n, [10] * n, 0, [False] * n),
        ([i % 3 for i in range(n)], [10] * n, 500, [i % 2 == 0 for i in range(n)]),
        ([i % 2 for i in range(n)], [10] * n, 1000, [rng.random() < 0.5 for _ in range(n)]),
    ]
    return cases
