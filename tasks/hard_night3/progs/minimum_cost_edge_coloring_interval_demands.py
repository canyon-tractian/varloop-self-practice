import random
import itertools

SPEC = '''
minimum_cost_edge_coloring_interval_demands(intervals, m, costs)

You are given n interval jobs. Each job i has a closed integer interval intervals[i] = [l_i, r_i], with 0 <= l_i <= r_i <= 10^9. There are m colors, indexed 0 through m - 1. costs[i] is a list of m nonnegative integers, where costs[i][c] is the cost of assigning job i to color c.

Assign every job to exactly one color so that any two overlapping jobs receive different colors. Two closed intervals overlap when max(l_i, l_j) <= min(r_i, r_j). Minimize the sum of assignment costs.

Return a tuple (total_cost, assignment), where assignment is a list of length n containing the chosen color index for each job in input order. If no assignment exists, return (None, None).

Input size limits: n up to 3000, m up to 5, the maximum number of pairwise overlapping intervals is at most 4, and costs are integers from 0 to 99. The solution must handle the largest allowed inputs in about a second.

Worked example:
intervals = [[0, 1], [1, 2], [2, 3]]
m = 2
costs = [[9, 0], [9, 0], [9, 0]]
The jobs overlap as A-B and B-C, while A and C do not overlap. Assign A color 1, B color 0, C color 1. Total cost is 0 + 9 + 0 = 9.
Return (9, [1, 0, 1]).
'''

ENTRY = "minimum_cost_edge_coloring_interval_demands"


def brute(intervals, m, costs):
    n = len(intervals)
    best_cost = None
    best_assignment = None
    for assignment in itertools.product(range(m), repeat=n):
        ok = True
        for i in range(n):
            li, ri = intervals[i]
            for j in range(i + 1, n):
                lj, rj = intervals[j]
                if max(li, lj) <= min(ri, rj) and assignment[i] == assignment[j]:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        total = 0
        for i in range(n):
            total += costs[i][assignment[i]]
        if best_cost is None or total < best_cost:
            best_cost = total
            best_assignment = list(assignment)
    if best_cost is None:
        return (None, None)
    return (best_cost, best_assignment)


def gen_small(rng):
    tuples = [
        ([], 1, []),
        ([[5, 5]], 1, [[3]]),
        ([[0, 0], [0, 0]], 1, [[1], [2]]),
        ([[0, 0], [1, 1]], 1, [[1], [2]]),
        ([[0, 2], [1, 3]], 2, [[5, 1], [2, 4]]),
        ([[0, 1], [1, 2], [2, 3]], 2, [[9, 0], [9, 0], [9, 0]]),
        ([[0, 10], [0, 10], [0, 10]], 3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        ([[0, 0], [0, 1], [1, 1]], 2, [[2, 0], [0, 2], [2, 0]]),
        ([[0, 0], [0, 0], [0, 0]], 3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        ([[0, 5], [2, 3], [4, 6]], 2, [[1, 9], [1, 9], [1, 9]]),
        ([[0, 2], [1, 1], [2, 2]], 2, [[0, 5], [5, 0], [0, 5]]),
        ([[0, 0], [0, 0]], 2, [[0, 0], [0, 0]]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 5)
        m = rng.randint(1, 3)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 3)
            r = l + rng.randint(0, 2)
            intervals.append([l, r])
        costs = [[rng.randint(0, 9) for _ in range(m)] for _ in range(n)]
        tuples.append((intervals, m, costs))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 3000
        m = 4
        intervals = [[i, i + 3] for i in range(n)]
        costs = [[rng.randint(0, 99) for _ in range(m)] for _ in range(n)]
        tuples.append((intervals, m, costs))
    return tuples
