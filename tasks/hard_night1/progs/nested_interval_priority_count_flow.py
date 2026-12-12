import itertools

SPEC = '''
nested_interval_priority_count_flow(intervals, demands, capacities)

You are given a family of weighted intervals and weighted demands.

- intervals is a list of tuples (left, right, weight, level).
  - left and right are integers, left <= right.
  - weight is an integer.
  - level is a non-negative integer nesting level.
  - All intervals are laminar: any two intervals are either disjoint or one contains the other.
- demands is a list of tuples (point, weight).
  - point is an integer.
  - weight is an integer.
- capacities is a list of non-negative integers indexed by level.
  - capacities[level] is the maximum number of intervals at that level that may be selected.

An assignment chooses a set of distinct intervals and assigns each chosen demand to at most one interval.
A demand (point, weight) may be assigned to interval (left, right, weight2, level) iff left <= point <= right.
For every level L, the number of selected intervals at level L must not exceed capacities[L].

Weights do not affect the objective. Return the maximum possible number of demands that can be assigned to distinct intervals under these rules.

Input size limits:
- 0 <= len(intervals) <= 140
- 0 <= len(demands) <= 140
- 0 <= level <= 139
- 0 <= capacities[level] <= 2
- coordinates are integers from 0 to 10^9
- A solution must handle the largest inputs in about one second.

Worked example:
intervals = [(0, 10, 5, 0), (2, 8, 3, 1), (4, 6, 1, 2)]
demands = [(5, 9), (5, 7), (5, 4), (1, 2)]
capacities = [1, 1, 1]
Return 3.
'''

ENTRY = "nested_interval_priority_count_flow"


def brute(intervals, demands, capacities):
    n = len(intervals)
    m = len(demands)

    contain = [
        [
            demands[j][0] >= intervals[i][0] and demands[j][0] <= intervals[i][1]
            for j in range(m)
        ]
        for i in range(n)
    ]

    def max_matching(options, size):
        order = sorted(range(len(options)), key=lambda j: len(options[j]))
        used = [False] * size
        best_local = 0

        def dfs(pos, count):
            nonlocal best_local
            if pos == len(order):
                if count > best_local:
                    best_local = count
                return
            j = order[pos]
            dfs(pos + 1, count)
            for k in options[j]:
                if not used[k]:
                    used[k] = True
                    dfs(pos + 1, count + 1)
                    used[k] = False

        dfs(0, 0)
        return best_local

    best = 0
    for size in range(0, min(n, m) + 1):
        if size <= best:
            continue
        for idxs in itertools.combinations(range(n), size):
            level_count = {}
            ok = True
            for i in idxs:
                lvl = intervals[i][3]
                c = level_count.get(lvl, 0) + 1
                level_count[lvl] = c
                if lvl >= len(capacities) or c > capacities[lvl]:
                    ok = False
                    break
            if not ok:
                continue
            options = [
                [k for k, i in enumerate(idxs) if contain[i][j]]
                for j in range(m)
            ]
            matched = max_matching(options, size)
            if matched > best:
                best = matched
                if best == m:
                    return best
    return best


def gen_small(rng):
    return [
        ([], [], []),
        ([], [(5, 1)], [1]),
        ([(0, 10, 5, 0)], [], [1]),
        ([(0, 10, 5, 0)], [(5, 1)], [1]),
        ([(0, 10, 5, 0)], [(5, 1)], [0]),
        ([(0, 10, 5, 0)], [(5, 1)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(5, 1), (5, 2)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(5, 1), (5, 2)], [1, 0]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(5, 1), (5, 2)], [0, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(5, 1), (5, 2)], [0, 0]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(1, 1), (5, 2)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(1, 1), (9, 2)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(1, 1), (9, 2), (5, 3)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1), (4, 6, 1, 2)], [(5, 1), (5, 2), (5, 3)], [1, 1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1), (4, 6, 1, 2)], [(5, 1), (5, 2), (5, 3)], [1, 1, 0]),
        ([(0, 10, 5, 0), (2, 8, 3, 1), (4, 6, 1, 2)], [(5, 1), (5, 2), (5, 3)], [1, 0, 1]),
        ([(0, 10, 5, 0), (20, 30, 4, 0)], [(5, 1), (25, 2)], [1, 1]),
        ([(0, 10, 5, 0), (20, 30, 4, 0)], [(5, 1), (25, 2)], [1]),
        ([(0, 10, 5, 0), (20, 30, 4, 0)], [(5, 1), (25, 2)], [2]),
        ([(0, 10, 5, 0), (2, 8, 3, 1), (4, 6, 1, 2)], [(5, 1), (5, 2), (5, 3), (5, 4)], [1, 1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(2, 1), (8, 2)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(2, 1), (8, 2), (5, 3)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(3, 1), (7, 2)], [1, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(3, 1), (7, 2)], [1, 0]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(3, 1), (7, 2)], [0, 1]),
        ([(0, 10, 5, 0), (2, 8, 3, 1)], [(3, 1), (7, 2)], [0, 2]),
        ([(0, 10, 5, 0), (2, 8, 3, 1), (4, 6, 1, 2)], [(5, 1), (5, 2), (5, 3), (5, 4)], [2, 2, 2]),
    ]


def gen_large(rng):
    out = []
    for _ in range(3):
        intervals = []
        for i in range(140):
            intervals.append((i, 279 - i, rng.randint(1, 100), i))
        demands = [(rng.randint(0, 279), rng.randint(1, 100)) for _ in range(140)]
        capacities = [rng.randint(0, 2) for _ in range(140)]
        out.append((intervals, demands, capacities))
    return out
