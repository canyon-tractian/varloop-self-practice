import random
import itertools

SPEC = '''
nested_xor_budget_matching_bottleneck(intervals, m)

You are given a list `intervals` of `n` nested intervals, ordered from outermost to innermost. Each interval is a tuple `(left, right, reward, xor_key)`. Nesting means: for `i < j`, `intervals[i].left <= intervals[j].left` and `intervals[i].right >= intervals[j].right`.

Choose exactly `m` distinct intervals such that all chosen intervals have the same `xor_key`. Maximize the minimum `reward` among the chosen intervals.

Return:
- the maximum achievable minimum reward as an integer, or
- `-1` if no choice of `m` distinct intervals with a common `xor_key` exists.

Rules:
- `0 <= n <= 200000`
- `1 <= m <= n`
- `0 <= reward <= 10**9`
- `0 <= xor_key <= 2**30`
- Intervals are guaranteed to be nested as described.
- The solution must handle the largest inputs in about one second.

Worked example:
intervals = [(0, 100, 10, 5), (10, 90, 20, 5), (20, 80, 30, 5)]
m = 2
All three intervals have xor_key 5. Choose the two intervals with rewards 20 and 30; the minimum reward is 20. Return 20.
'''

ENTRY = "nested_xor_budget_matching_bottleneck"

def brute(intervals, m):
    n = len(intervals)
    if m < 1 or m > n:
        return -1
    best = None
    for idxs in itertools.combinations(range(n), m):
        keys = [intervals[i][3] for i in idxs]
        if len(set(keys)) != 1:
            continue
        mn = min(intervals[i][2] for i in idxs)
        if best is None or mn > best:
            best = mn
    return -1 if best is None else best

def _nested_intervals(rng, n, reward_lo=0, reward_hi=100):
    intervals = []
    for i in range(n):
        left = i
        right = 2 * n - i
        reward = rng.randint(reward_lo, reward_hi)
        xor_key = rng.randint(0, 3)
        intervals.append((left, right, reward, xor_key))
    return intervals

def gen_small(rng):
    cases = [
        ([], 1),
        ([(0, 10, 5, 7)], 1),
        ([(0, 10, 5, 7)], 2),
        ([(0, 10, 3, 1), (1, 9, 9, 1)], 2),
        ([(0, 10, 9, 1), (1, 9, 3, 1)], 2),
        ([(0, 10, 9, 1), (1, 9, 8, 2)], 2),
        ([(0, 10, 1, 4), (1, 9, 2, 4), (2, 8, 3, 4)], 2),
        ([(0, 10, 3, 4), (1, 9, 2, 4), (2, 8, 1, 4)], 2),
        ([(0, 10, 5, 9), (1, 9, 4, 9), (2, 8, 3, 9), (3, 7, 2, 9)], 3),
        ([(0, 10, 2, 9), (1, 9, 3, 9), (2, 8, 4, 9), (3, 7, 5, 9)], 3),
        ([(0, 10, 10, 1), (1, 9, 1, 1), (2, 8, 1, 1), (3, 7, 9, 2), (4, 6, 8, 2), (5, 5, 7, 2)], 2),
        ([(0, 10, 5, 1), (1, 9, 5, 1), (2, 8, 5, 2), (3, 7, 5, 2)], 2),
        ([(0, 10, 0, 0), (1, 9, 10**9, 0)], 2),
        ([(0, 10, 123, 2**30), (1, 9, 456, 2**30)], 2),
        ([(0, 10, 7, 3), (1, 9, 8, 3), (2, 8, 9, 3)], 3),
        ([(0, 10, 7, 3), (1, 9, 8, 3), (2, 8, 9, 3)], 1),
        ([(0, 10, 4, 1), (1, 9, 4, 1), (2, 8, 4, 1), (3, 7, 4, 1)], 4),
        ([(0, 10, 6, 1), (1, 9, 6, 2), (2, 8, 6, 3)], 2),
        ([(0, 10, 2, 5), (1, 9, 8, 5), (2, 8, 5, 5)], 2),
        ([(0, 10, 1, 1), (1, 9, 2, 2), (2, 8, 3, 3), (3, 7, 4, 4)], 2),
        ([(0, 10, 9, 9), (1, 9, 8, 9), (2, 8, 7, 9), (3, 7, 6, 9), (4, 6, 5, 9)], 5),
        ([(0, 10, 9, 9), (1, 9, 8, 9), (2, 8, 7, 9), (3, 7, 6, 9), (4, 6, 5, 9)], 4),
        ([(0, 10, 50, 0), (1, 9, 40, 0), (2, 8, 30, 0), (3, 7, 20, 0)], 2),
        ([(0, 10, 1, 1), (1, 9, 2, 1), (2, 8, 3, 1), (3, 7, 4, 1), (4, 6, 5, 1)], 3),
        ([(0, 10, 100, 7), (1, 9, 90, 7), (2, 8, 80, 7), (3, 7, 70, 7)], 2),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        intervals = _nested_intervals(rng, n, 0, 20)
        m = rng.randint(1, max(1, n)) if n > 0 else 1
        cases.append((intervals, m))
    return cases[:25]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 1000
        intervals = []
        for i in range(n):
            left = i
            right = 2 * n - i
            reward = rng.randint(0, 10**9)
            xor_key = rng.randint(0, 99)
            intervals.append((left, right, reward, xor_key))
        cases.append((intervals, m))
    return cases
