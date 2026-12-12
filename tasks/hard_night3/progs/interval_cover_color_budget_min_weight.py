import random

SPEC = '''
interval_cover_color_budget_min_weight(intervals, L, R, quotas)

Given weighted closed intervals and a required interval [L, R], choose a subset of intervals whose union covers [L, R]. Each chosen interval has a color, and the number of chosen intervals of each color may not exceed that color's quota. Minimize the sum of chosen interval weights.

Signature:
    interval_cover_color_budget_min_weight(intervals, L, R, quotas)

Arguments:
    intervals: list of tuples (start, end, weight, color)
        start and end are integers, start < end, weight is a nonnegative integer,
        color is a string. Intervals may extend outside [L, R].
    L, R: integers with L < R.
    quotas: dict mapping color -> nonnegative integer maximum number of chosen intervals of that color.

Return value:
    The minimum total weight of a valid chosen subset, or None if no subset covers [L, R] while respecting quotas.

Rules:
    - An interval covers a point x iff start <= x <= end.
    - A chosen subset covers [L, R] iff every point of [L, R] is covered by at least one chosen interval.
    - For every color c, the number of chosen intervals with color c is at most quotas.get(c, 0).
    - Weights are summed over chosen intervals.
    - Ties in minimum weight are irrelevant; return the minimum weight value only.

Input size limits:
    - 0 <= len(intervals) <= 120
    - at most 3 distinct colors
    - each quota is 0, 1, or 2
    - coordinates are integers in [-1000, 1000]
    - weights are integers in [0, 10**9]
    - The solution must handle the largest sizes in about a second.

Worked example:
    intervals = [(0, 10, 5, 'a'), (0, 5, 1, 'b'), (5, 10, 1, 'b'), (0, 10, 2, 'a')]
    L = 0, R = 10
    quotas = {'a': 1, 'b': 2}
    Returns 2, using (0, 5, 1, 'b') and (5, 10, 1, 'b').
'''

ENTRY = "interval_cover_color_budget_min_weight"

def brute(intervals, L, R, quotas):
    best = None
    n = len(intervals)
    for mask in range(1, 1 << n):
        chosen = [intervals[i] for i in range(n) if (mask >> i) & 1]
        counts = {}
        ok = True
        for _, _, _, color in chosen:
            counts[color] = counts.get(color, 0) + 1
            if counts[color] > quotas.get(color, 0):
                ok = False
                break
        if not ok:
            continue
        current = L
        for start, end, _, _ in sorted(chosen, key=lambda item: (item[0], item[1])):
            if start <= current:
                if end > current:
                    current = end
            else:
                ok = False
                break
        if ok and current >= R:
            total = sum(weight for _, _, weight, _ in chosen)
            if best is None or total < best:
                best = total
    return best

def gen_small(rng):
    cases = [
        ([], 0, 10, {}),
        ([(0, 10, 5, 'a')], 0, 10, {'a': 1}),
        ([(0, 5, 1, 'a')], 0, 10, {'a': 1}),
        ([(0, 10, 5, 'a')], 0, 10, {'a': 0}),
        ([(0, 5, 1, 'a'), (5, 10, 1, 'a')], 0, 10, {'a': 1}),
        ([(0, 5, 1, 'a'), (5, 10, 1, 'a')], 0, 10, {'a': 2}),
        ([(0, 10, 3, 'a'), (0, 10, 4, 'b')], 0, 10, {'a': 1, 'b': 1}),
        ([(0, 10, 3, 'a'), (0, 10, 3, 'b')], 0, 10, {'a': 1, 'b': 1}),
        ([(-5, 15, 7, 'a')], 0, 10, {'a': 1}),
        ([(0, 10, 0, 'a')], 0, 10, {'a': 1}),
        ([(0, 10, 10 ** 9, 'a')], 0, 10, {'a': 1}),
        ([(0, 5, 2, 'a'), (5, 10, 2, 'a'), (0, 10, 4, 'b')], 0, 10, {'a': 2, 'b': 1}),
    ]
    for _ in range(15):
        n = rng.randint(0, 7)
        colors = ['a', 'b', 'c'][:rng.randint(1, 3)]
        intervals = []
        for _ in range(n):
            start = rng.randint(-2, 8)
            end = start + rng.randint(1, 6)
            weight = rng.randint(0, 20)
            color = rng.choice(colors)
            intervals.append((start, end, weight, color))
        quotas = {color: rng.randint(0, 2) for color in colors}
        cases.append((intervals, 0, 10, quotas))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(119):
            start = rng.randint(0, 80)
            end = start + rng.randint(5, 40)
            weight = rng.randint(1, 1000)
            color = rng.choice(['a', 'b', 'c'])
            intervals.append((start, end, weight, color))
        intervals.append((0, 100, 10000, 'a'))
        cases.append((intervals, 0, 100, {'a': 2, 'b': 2, 'c': 2}))
    return cases
