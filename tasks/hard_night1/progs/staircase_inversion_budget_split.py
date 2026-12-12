import itertools

SPEC = '''
staircase_inversion_budget_split(a, budget)

Given a list `a` of integers and a nonnegative integer `budget`, partition the sequence into consecutive nonempty runs. Every run must be strictly increasing. The cost of a partition is the number of pairs `(i, j)` such that `i` comes before `j` in `a`, `a[i] > a[j]`, and `i` and `j` lie in different runs.

Return the minimum number of runs whose cost is at most `budget`. Return `-1` if no valid partition satisfies the budget.

Rules:
- `a` may be empty; an empty list has minimum run count `0`.
- Each run must contain at least one element.
- A run is valid only if every element is greater than the previous element in that run.
- Runs are consecutive and cover `a` exactly once.
- The cost counts only inversions between different runs, not inversions inside a run.
- `0 <= len(a) <= 2500`.
- `0 <= budget <= 1000000000`.
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [2, 1, 3]`, `budget = 1`.
Split into `[2]` and `[1, 3]`. The only inter-run inversion is `2 > 1`, so the cost is `1`. The minimum number of runs is `2`.
'''

ENTRY = "staircase_inversion_budget_split"


def brute(a, budget):
    n = len(a)
    if n == 0:
        return 0
    for k in range(1, n + 1):
        for cuts in itertools.combinations(range(1, n), k - 1):
            runs = []
            start = 0
            for cut in cuts:
                runs.append(a[start:cut])
                start = cut
            runs.append(a[start:])

            valid = True
            for run in runs:
                for i in range(1, len(run)):
                    if not run[i] > run[i - 1]:
                        valid = False
                        break
                if not valid:
                    break
            if not valid:
                continue

            cost = 0
            for i in range(len(runs)):
                for j in range(i + 1, len(runs)):
                    for x in runs[i]:
                        for y in runs[j]:
                            if x > y:
                                cost += 1

            if cost <= budget:
                return k
    return -1


def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 3),
        ([9], 0),
        ([9], 4),
        ([1, 2, 3, 4], 0),
        ([1, 2, 3, 4], 7),
        ([4, 3, 2, 1], 6),
        ([4, 3, 2, 1], 5),
        ([2, 1], 0),
        ([2, 1], 1),
        ([1, 2, 1], 0),
        ([1, 2, 1], 1),
        ([1, 1], 0),
        ([5, 5, 5], 0),
        ([3, 1, 2], 2),
        ([3, 1, 2], 1),
        ([10 ** 9, -10 ** 9], 0),
        ([10 ** 9, -10 ** 9], 1),
        ([-10 ** 9, 10 ** 9], 0),
        ([2, 2, 1], 3),
        ([2, 2, 1], 2),
        ([1, 3, 2, 4], 1),
        ([1, 3, 2, 4], 0),
        ([7, 8, 7, 9], 1),
        ([7, 8, 7, 9], 0),
    ]
    for _ in range(14):
        n = rng.randint(0, 6)
        a = [rng.randint(-3, 3) for _ in range(n)]
        budget = rng.randint(0, 8)
        tuples.append((a, budget))
    return tuples


def gen_large(rng):
    n = 2500
    increasing = list(range(n))
    descending = list(range(n, 0, -1))
    random_values = [rng.randint(0, 20) for _ in range(n)]
    return [
        (increasing, 0),
        (descending, 0),
        (random_values, 5000),
    ]
