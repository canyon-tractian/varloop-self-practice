import itertools

SPEC = '''
merge_sorted_runs_with_compatibility_matrix(runs, compat)

You are given n sorted runs. Each run is a nonempty list of integers that is nondecreasing.
You may permute the runs and concatenate them into one sequence. The concatenation is valid
exactly when, for every adjacent pair (i, j) in the chosen order, max(runs[i]) <= min(runs[j]).
The cost of a valid adjacent pair (i, j) is compat[i][j]. compat is an n x n matrix of
nonnegative integers; compat[i][i] is ignored. Return the minimum total cost over all valid
permutations of the n runs. If no valid permutation exists, return -1.

Rules:
- runs is a list of n lists of ints. Each run has length at least 1 and is nondecreasing.
- compat is a list of n lists of n ints.
- The empty input returns 0. A single run returns 0.
- Values may be negative. Duplicate values inside or across runs are allowed.
- Input size limits: n <= 18, each run length <= 5, integer values up to 10^9 in absolute value,
  and compat entries up to 10^6. The solution must handle the largest sizes in about a second.

Worked example:
merge_sorted_runs_with_compatibility_matrix(
    [[1, 2], [2, 3], [4, 5]],
    [[0, 10, 100], [20, 0, 30], [40, 50, 0]]
) == 40
because the only valid order is run 0, run 1, run 2, with cost compat[0][1] + compat[1][2] = 10 + 30 = 40.
'''

ENTRY = "merge_sorted_runs_with_compatibility_matrix"


def brute(runs, compat):
    n = len(runs)
    if n == 0:
        return 0
    maxes = [max(run) for run in runs]
    mins = [min(run) for run in runs]
    best = None
    for perm in itertools.permutations(range(n)):
        ok = True
        cost = 0
        for a, b in zip(perm, perm[1:]):
            if maxes[a] <= mins[b]:
                cost += compat[a][b]
            else:
                ok = False
                break
        if ok and (best is None or cost < best):
            best = cost
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], []),
        ([[7]], [[123]]),
        ([[1, 2, 3]], [[5]]),
        ([[1, 2], [2, 3]], [[0, 7], [5, 0]]),
        ([[1, 2], [3, 4]], [[0, 10], [20, 0]]),
        ([[1, 2], [2, 3]], [[0, 100], [1, 0]]),
        ([[1, 2], [1, 2]], [[0, 3], [4, 0]]),
        ([[1, 5], [2, 3], [6, 7]], [[0, 1, 2], [3, 0, 4], [5, 6, 0]]),
        ([[1, 2], [2, 4], [3, 5]], [[0, 1, 2], [3, 0, 4], [5, 6, 0]]),
        ([[10**9, 10**9 + 5], [10**9 + 5, 10**9 + 9]], [[0, 999999], [888888, 0]]),
        ([[-10**9, -10**9 + 2], [-10**9 + 2, -10**9 + 4]], [[0, 123], [456, 0]]),
        ([[2, 2, 2], [2, 2]], [[0, 9], [8, 0]]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 4)
        runs = []
        for _ in range(n):
            length = rng.randint(1, 3)
            start = rng.randint(-5, 5)
            run = [start]
            for _ in range(length - 1):
                run.append(run[-1] + rng.randint(0, 3))
            runs.append(run)
        compat = [
            [0 if i == j else rng.randint(0, 20) for j in range(n)]
            for i in range(n)
        ]
        cases.append((runs, compat))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 18
        runs = []
        for _ in range(n):
            length = rng.randint(1, 5)
            start = rng.randint(-10**9, 10**9)
            run = [start]
            for _ in range(length - 1):
                run.append(run[-1] + rng.randint(0, 10**6))
            runs.append(run)
        compat = [
            [0 if i == j else rng.randint(0, 10**6) for j in range(n)]
            for i in range(n)
        ]
        cases.append((runs, compat))
    return cases
