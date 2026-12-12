SPEC = '''
weighted_interval_scheduling_with_revenue(intervals, budget)

You are given a list `intervals` of `n` four-tuples `(start, end, weight, revenue)`.
Each interval occupies the half-open time range `[start, end)`.
Two intervals are compatible when one ends at or before the other starts:
`end_i <= start_j` for some ordering of the two intervals.
Intervals touching at an endpoint are compatible.

You may select any set of mutually compatible intervals.
The selected intervals must satisfy:

    sum(weight of selected intervals) <= budget

Maximize:

    sum(revenue of selected intervals)

Return the maximum achievable revenue as an integer.
If no interval can be selected, return `0`.

Input limits:
- `0 <= n <= 1200`
- `0 <= budget <= 3000`
- `weight` is one of `1`, `2`, `3`
- `0 <= revenue <= 1000000`
- `0 <= start < end <= 1000000000`
- `intervals` may be given in any order.

The solution must handle the largest sizes in about a second.

Worked example:
    intervals = [(0, 10, 1, 5), (5, 15, 2, 8), (10, 20, 1, 7)]
    budget = 2
    returns 12

Reason: select `(0, 10, 1, 5)` and `(10, 20, 1, 7)`; they are compatible,
their total weight is `1 + 1 = 2`, and their total revenue is `5 + 7 = 12`.
'''

ENTRY = "weighted_interval_scheduling_with_revenue"

def brute(intervals, budget):
    n = len(intervals)
    best = 0
    for mask in range(1, 1 << n):
        total_weight = 0
        total_revenue = 0
        selected = []
        for i in range(n):
            if (mask >> i) & 1:
                start, end, weight, revenue = intervals[i]
                total_weight += weight
                total_revenue += revenue
                selected.append((start, end))
        if total_weight > budget:
            continue
        selected.sort(key=lambda item: (item[0], item[1]))
        ok = True
        prev_end = None
        for start, end in selected:
            if prev_end is not None and start < prev_end:
                ok = False
                break
            if prev_end is None:
                prev_end = end
            else:
                prev_end = max(prev_end, end)
        if ok and total_revenue > best:
            best = total_revenue
    return best

def gen_small(rng):
    edge_cases = [
        ([], 0),
        ([], 10),
        ([(0, 5, 1, 3)], 0),
        ([(0, 5, 1, 3)], 1),
        ([(0, 5, 3, 9)], 2),
        ([(0, 5, 3, 9)], 3),
        ([(0, 5, 1, 4), (5, 10, 1, 6)], 2),
        ([(0, 5, 1, 4), (4, 6, 1, 7)], 2),
        ([(0, 5, 2, 4), (5, 10, 2, 6)], 3),
        ([(0, 5, 2, 4), (5, 10, 2, 6)], 4),
        ([(0, 5, 1, 4), (2, 7, 1, 9), (5, 9, 1, 5)], 2),
        ([(0, 5, 1, 4), (5, 9, 1, 4)], 2),
        ([(0, 5, 1, 4), (2, 7, 1, 4)], 2),
        ([(0, 5, 1, 0)], 1),
        ([(0, 5, 3, 100), (5, 10, 3, 100)], 6),
        ([(0, 5, 3, 100), (5, 10, 3, 100)], 5),
        ([(0, 5, 1, 10), (0, 5, 1, 20)], 2),
        ([(0, 5, 1, 10), (0, 5, 1, 20), (5, 10, 1, 30)], 3),
    ]
    cases = list(edge_cases)
    for _ in range(12):
        n = rng.randint(0, 8)
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 20)
            end = start + rng.randint(1, 10)
            weight = rng.randint(1, 3)
            revenue = rng.randint(0, 20)
            intervals.append((start, end, weight, revenue))
        budget = rng.randint(0, 8)
        cases.append((intervals, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(1200):
            start = rng.randint(0, 2500)
            end = start + rng.randint(1, 40)
            weight = rng.randint(1, 3)
            revenue = rng.randint(1, 1000)
            intervals.append((start, end, weight, revenue))
        cases.append((intervals, 3000))
    return cases
