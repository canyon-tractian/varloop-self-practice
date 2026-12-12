import random
import itertools

SPEC = '''
weighted_interval_matching_count_color_ci(intervals, color_limits)

You are given n weighted intervals on a line and a color budget for each color.
Each interval is [start, end) with integer start < end, integer weight, and integer color.
Intervals are pairwise disjoint when one ends at or before the other starts.
Choose a set of pairwise disjoint intervals maximizing the sum of weights, subject to:
for every color c, the number of chosen intervals of color c is at most color_limits[c].

Return a tuple (max_weight, optimal_count), where optimal_count is the number of
feasible chosen sets that achieve max_weight. The empty set is always feasible.

Input limits:
- 0 <= n <= 4000
- number of colors C <= 3
- len(color_limits) == C, each color_limits[c] is an integer from 0 to 3
- 0 <= start < end <= 10^9
- weights are integers from -1000 to 1000
- colors are integers from 0 to C-1

The solution must handle the largest inputs in about one second.

Worked example:
intervals = [[0, 10, 5, 0], [5, 15, 7, 0], [10, 20, 6, 1]]
color_limits = [1, 1]

The disjoint pairs are {0, 2} only; interval 0 overlaps interval 1 and interval 1
overlaps interval 2. The best feasible set is {0, 2} with weight 5 + 6 = 11.
Return (11, 1).
'''

ENTRY = "weighted_interval_matching_count_color_ci"

def brute(intervals, color_limits):
    intervals = [tuple(map(int, iv)) for iv in intervals]
    C = len(color_limits)
    n = len(intervals)

    best = 0
    count = 1  # the empty set
    for r in range(1, n + 1):
        for idxs in itertools.combinations(range(n), r):
            chosen = [intervals[i] for i in idxs]

            ok = True
            for i in range(len(chosen)):
                s1, e1, _, _ = chosen[i]
                for j in range(i + 1, len(chosen)):
                    s2, e2, _, _ = chosen[j]
                    if not (e1 <= s2 or e2 <= s1):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue

            counts = [0] * C
            for _, _, _, c in chosen:
                counts[c] += 1
                if counts[c] > color_limits[c]:
                    ok = False
                    break
            if not ok:
                continue

            total = sum(w for _, _, w, _ in chosen)
            if total > best:
                best = total
                count = 1
            elif total == best:
                count += 1

    return (best, count)

def gen_small(rng):
    cases = [
        ([], [1]),
        ([[0, 10, 5, 0]], [1]),
        ([[0, 10, 5, 0], [5, 15, 5, 0]], [1]),
        ([[0, 10, 5, 0], [10, 20, 5, 0]], [1]),
        ([[0, 10, 5, 0]], [0]),
        ([[0, 10, 5, 0], [0, 10, 5, 1]], [1, 1]),
        ([[10 ** 9, 10 ** 9 + 5, 100, 0]], [1]),
        ([[0, 10, 5, 0], [0, 10, 7, 1]], [1, 1]),
        ([[0, 10, 5, 0], [0, 10, 5, 0]], [1]),
        ([[0, 10, 1, 0], [2, 3, 100, 0]], [1]),
        ([[0, 5, 1, 0], [5, 10, 2, 0], [10, 15, 3, 0]], [2]),
        ([[0, 5, 1, 0], [5, 10, 2, 0], [10, 15, 3, 0]], [3]),
        ([[0, 10, 0, 0], [0, 10, 0, 1]], [1, 1]),
        ([[0, 10, -5, 0]], [1]),
    ]

    while len(cases) < 25:
        n = rng.randrange(0, 7)
        C = rng.choice([1, 2, 3])
        color_limits = [rng.randrange(0, 3) for _ in range(C)]
        intervals = []
        for _ in range(n):
            s = rng.randrange(0, 8)
            e = s + rng.randrange(1, 4)
            w = rng.randrange(-5, 10)
            c = rng.randrange(0, C)
            intervals.append([s, e, w, c])
        cases.append((intervals, color_limits))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 4000
        C = 3
        color_limits = [3, 3, 3]
        intervals = []
        for _ in range(n):
            s = rng.randrange(0, 20000)
            e = s + rng.randrange(1, 80)
            w = rng.randrange(-50, 100)
            c = rng.randrange(0, C)
            intervals.append([s, e, w, c])
        cases.append((intervals, color_limits))
    return cases
