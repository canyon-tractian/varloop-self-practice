import itertools

SPEC = '''
interval_overlap_conflict_coloring_min_cost(intervals, color_costs)

Given n half-open integer intervals [l_i, r_i), with l_i < r_i, and m colors numbered 0..m-1, assign each interval a color. Interval i and interval j conflict when they overlap, meaning max(l_i, l_j) < min(r_i, r_j). Conflicting intervals must receive different colors. color_costs[i][c] is the nonnegative integer cost of assigning interval i color c. Return the minimum possible sum of color_costs over all feasible assignments. If no feasible assignment exists, return None.

Rules:
- intervals is a list of [l, r] pairs.
- color_costs is an n by m list of nonnegative integer costs.
- Colors are not otherwise constrained; non-conflicting intervals may share a color.
- The returned value is only the minimum total cost, not the assignment.
- Ties in cost are irrelevant because only the cost is returned.

Input size limits:
- n up to 300.
- m up to 4.
- The maximum number of intervals overlapping at any point is at most 3.
- Costs are nonnegative integers up to 1,000,000.
- The solution must handle the largest inputs in about one second.

Worked example:
intervals = [[0, 2], [1, 3], [2, 4]]
color_costs = [[5, 1], [2, 3], [4, 0]]
The intervals overlap as A-B and B-C, while A and C do not overlap. Assign A color 1, B color 0, C color 1. The total cost is 1 + 2 + 0 = 3, which is minimal.
Return: 3
'''

ENTRY = "interval_overlap_conflict_coloring_min_cost"


def brute(intervals, color_costs):
    n = len(intervals)
    if n == 0:
        return 0
    if not color_costs:
        return None
    m = len(color_costs[0])
    if m == 0:
        return None

    best = None
    for assign in itertools.product(range(m), repeat=n):
        ok = True
        total = 0
        for i in range(n):
            total += color_costs[i][assign[i]]
        for i in range(n):
            li, ri = intervals[i]
            for j in range(i + 1, n):
                lj, rj = intervals[j]
                if max(li, lj) < min(ri, rj) and assign[i] == assign[j]:
                    ok = False
                    break
            if not ok:
                break
        if ok and (best is None or total < best):
            best = total
    return best


def gen_small(rng):
    cases = [
        ([], []),
        ([[0, 1]], [[5]]),
        ([[0, 1]], [[3, 4]]),
        ([[0, 1], [2, 3]], [[1, 2], [3, 4]]),
        ([[0, 2], [2, 4]], [[5, 6], [7, 8]]),
        ([[0, 2], [1, 3]], [[1, 2], [3, 4]]),
        ([[0, 2], [1, 3], [2, 4]], [[5, 1], [2, 3], [4, 0]]),
        ([[0, 3], [0, 3], [0, 3]], [[1, 2], [3, 4], [5, 6]]),
        ([[0, 3], [0, 3], [0, 3]], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        ([[0, 1], [2, 3]], [[1, 1], [2, 2]]),
        ([[0, 1], [0, 1]], [[10 ** 9, 10 ** 9 + 1], [10 ** 9 + 2, 10 ** 9]]),
        ([[0, 1], [1, 2], [2, 3]], [[0, 0], [0, 0], [0, 0]]),
        ([[0, 4], [1, 2], [3, 5]], [[1, 2], [3, 4], [5, 6]]),
        ([[0, 10]], [[100, 200, 300]]),
        ([[0, 1], [0, 1], [0, 1], [0, 1]], [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]),
        ([[0, 1], [0, 1], [0, 1]], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        ([[0, 1], [0, 1]], [[0, 0], [0, 0]]),
        ([[0, 1], [2, 3]], [[5], [7]]),
        ([[0, 1], [0, 1]], [[5], [7]]),
        ([[0, 3], [1, 2], [2, 4]], [[2, 1], [3, 4], [5, 6]]),
    ]
    for _ in range(18):
        n = rng.randint(0, 4)
        m = rng.randint(1, 3)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 3)
            r = l + rng.randint(1, 2)
            intervals.append([l, r])
        color_costs = [[rng.randint(0, 9) for _ in range(m)] for _ in range(n)]
        cases.append((intervals, color_costs))
    return cases


def gen_large(rng):
    cases = []
    for m in (4, 3, 4):
        n = 300
        intervals = [[i, i + 3] for i in range(n)]
        color_costs = [[rng.randint(0, 20) for _ in range(m)] for _ in range(n)]
        cases.append((intervals, color_costs))
    return cases
