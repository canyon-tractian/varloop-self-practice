SPEC = '''capacity_constrained_interval_select_lex: select maximum-weight intervals under capacities with lexicographic tiebreaks.

Function signature:
    capacity_constrained_interval_select_lex(intervals, capacity)

Input:
    intervals: a list of n interval tuples (start, end, weight). Each interval has start < end.
    capacity: an integer 0 <= capacity <= n.

Rules:
    Choose a subset S of interval indices, |S| <= capacity, such that the chosen intervals are pairwise non-overlapping.
    Two intervals are non-overlapping when, after sorting by start, every earlier interval's end is <= the next interval's start.
    Maximize the sum of the chosen intervals' weights.
    Among all feasible subsets achieving the maximum weight, choose the one whose sorted list of indices is lexicographically smallest.
    If one sorted index list is a prefix of another, the shorter list is smaller.

Return value:
    A tuple (best_weight, selected_indices), where best_weight is an integer and selected_indices is a list of indices in increasing order.

Input size limits:
    0 <= n <= 400, 0 <= capacity <= n.
    start, end are integers with start < end.
    weight is an integer.
    The three largest test cases must be solved in about one second total.

Worked example:
    intervals = [(0, 10, 5), (5, 15, 7), (10, 20, 6)]
    capacity = 2
    Feasible choices include {0, 2} with weight 5 + 6 = 11.
    Return (11, [0, 2]).
'''

ENTRY = "capacity_constrained_interval_select_lex"

def brute(intervals, capacity):
    n = len(intervals)
    best = None
    max_r = min(capacity, n)
    for r in range(0, max_r + 1):
        for idxs in itertools.combinations(range(n), r):
            ivs = [intervals[i] for i in idxs]
            ivs.sort(key=lambda item: (item[0], item[1]))
            ok = True
            for j in range(1, len(ivs)):
                if ivs[j - 1][1] > ivs[j][0]:
                    ok = False
                    break
            if not ok:
                continue
            weight = 0
            for i in idxs:
                weight += intervals[i][2]
            key = (-weight, idxs)
            if best is None or key < best:
                best = key
    if best is None:
        return (0, [])
    return (-best[0], list(best[1]))

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([(0, 10, 5)], 0),
        ([(0, 10, 5)], 1),
        ([(0, 10, 5)], 10),
        ([(0, 10, 5), (5, 15, 7)], 1),
        ([(0, 10, 5), (10, 20, 5)], 2),
        ([(0, 10, 5), (10, 20, 5)], 1),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5)], 2),
        ([(0, 10, -3), (10, 20, -4)], 2),
        ([(0, 10, 5), (0, 10, 5)], 1),
        ([(0, 10, 5), (10, 20, 4), (20, 30, 6)], 2),
        ([(0, 10, 1), (1, 2, 100), (2, 3, 1)], 2),
        ([(0, 5, 9), (5, 10, 9), (10, 15, 9), (15, 20, 9)], 3),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 10)
            end = start + rng.randint(1, 5)
            weight = rng.randint(-3, 6)
            intervals.append((start, end, weight))
        capacity = rng.randint(0, n)
        cases.append((intervals, capacity))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 400
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 1000)
            end = start + rng.randint(1, 50)
            weight = rng.randint(-100, 100)
            intervals.append((start, end, weight))
        capacity = 50
        cases.append((intervals, capacity))
    return cases
