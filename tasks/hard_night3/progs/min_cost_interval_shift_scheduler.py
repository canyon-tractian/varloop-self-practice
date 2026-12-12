import random
import itertools

SPEC = """
min_cost_interval_shift_scheduler(workers, shifts, options, costs, incompatible)

Assign workers to shift intervals with per-option costs and adjacent incompatibility constraints.

Arguments:
- workers: non-negative integer n, the number of workers, indexed 0..n-1.
- shifts: list of m intervals [start, end], with 0 <= start < end. Shift indices are 0..m-1.
- options: list of n positive integers q_i, the number of options available to worker i.
- costs: nested list costs[i][j][p], the integer cost of worker i choosing shift j and option p, where 0 <= p < q_i.
- incompatible: list of worker indices i such that workers i and i+1 are incompatible. Only adjacent pairs are constrained.

Rules:
- Every worker must choose exactly one shift and exactly one option.
- Two intervals [s1, e1] and [s2, e2] overlap iff not (e1 <= s2 or e2 <= s1).
- If i is in incompatible, the shifts chosen by workers i and i+1 must not overlap.
- The objective is the sum of the chosen per-option costs.
- Return the minimum possible total cost as an integer. If no assignment satisfies the constraints, return -1.

Input limits:
- 0 <= workers <= 150.
- 0 <= len(shifts) <= 60.
- 1 <= options[i] <= 4.
- 0 <= costs[i][j][p] <= 10**9.
- incompatible contains only values from 0 to workers-2.
- A correct solution must handle the largest inputs in about one second.

Worked example:
min_cost_interval_shift_scheduler(
    2,
    [[0, 10], [20, 30]],
    [2, 1],
    [[[1, 2], [5, 6]], [[10], [20]]],
    [0]
)
returns 15.
"""

ENTRY = "min_cost_interval_shift_scheduler"


def brute(workers, shifts, options, costs, incompatible):
    n = workers
    if n == 0:
        return 0
    m = len(shifts)
    choices = []
    for i in range(n):
        q = options[i]
        ch = []
        for j in range(m):
            for p in range(q):
                ch.append((j, p, costs[i][j][p]))
        choices.append(ch)
    best = None
    for combo in itertools.product(*choices):
        ok = True
        for i in incompatible:
            j1 = combo[i][0]
            j2 = combo[i + 1][0]
            s1, e1 = shifts[j1]
            s2, e2 = shifts[j2]
            if not (e1 <= s2 or e2 <= s1):
                ok = False
                break
        if not ok:
            continue
        total = sum(item[2] for item in combo)
        if best is None or total < best:
            best = total
    if best is None:
        return -1
    return best


def gen_small(rng):
    cases = [
        (0, [], [], [], []),
        (1, [[0, 10]], [1], [[[7]]], []),
        (1, [[0, 10], [20, 30]], [2], [[[1, 2], [3, 4]]], []),
        (2, [[0, 10], [20, 30]], [2, 1], [[[1, 2], [5, 6]], [[10], [20]]], [0]),
        (2, [[0, 10]], [1, 1], [[[5]], [[7]]], [0]),
        (1, [[0, 10], [20, 30]], [1], [[[5], [5]]], []),
        (1, [[0, 10]], [1], [[[10 ** 9]]], []),
        (3, [[0, 5], [10, 15], [20, 25]], [1, 1, 1], [[[3], [4], [5]], [[1], [2], [6]], [[8], [9], [10]]], [0, 1]),
        (2, [[0, 10], [5, 15]], [1, 1], [[[1], [2]], [[3], [4]]], [0]),
        (2, [[0, 10], [20, 30]], [1, 1], [[[9], [8]], [[7], [6]]], []),
        (3, [[0, 10], [20, 30], [40, 50]], [2, 2, 2], [[[1, 9], [2, 8], [3, 7]], [[4, 9], [5, 8], [6, 7]], [[7, 9], [8, 8], [9, 7]]], [1]),
        (1, [[0, 10]], [3], [[[5, 1, 9]]], []),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 3)
        m = rng.randint(1, 3) if n else 0
        shifts = []
        for j in range(m):
            start = j * 10
            shifts.append([start, start + rng.choice([5, 10, 15])])
        options = [rng.randint(1, 2) for _ in range(n)]
        costs = [[[rng.randint(0, 20) for _ in range(options[i])] for _ in range(m)] for i in range(n)]
        incompatible = [i for i in range(n - 1) if rng.random() < 0.3]
        cases.append((n, shifts, options, costs, incompatible))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 140
        m = 55
        shifts = [[j * 10, j * 10 + 5] for j in range(m)]
        options = [3 for _ in range(n)]
        costs = [[[rng.randint(0, 100) for _ in range(3)] for _ in range(m)] for _ in range(n)]
        incompatible = []
        cases.append((n, shifts, options, costs, incompatible))
    return cases
