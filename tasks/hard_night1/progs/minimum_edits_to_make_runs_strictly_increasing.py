import itertools

SPEC = '''
minimum_edits_to_make_runs_strictly_increasing(runs)

You are given a run-length encoded string as a list of positive integers `runs`, where `runs[i]` is the length of the i-th run. The characters themselves are implicit and do not matter.

An edit operation chooses an index `i` and changes `runs[i]` by exactly 1: either increment it by 1 or decrement it by 1, provided the result remains at least 1. You may perform any number of edit operations.

Return the minimum number of edit operations needed so that the final list of run lengths is strictly increasing:

final[0] < final[1] < ... < final[m-1]

Input limits:

- 0 <= len(runs) <= 200000
- 1 <= runs[i] <= 10^9
- The solution must handle the largest inputs in about one second.

Example:

minimum_edits_to_make_runs_strictly_increasing([2, 2, 1])

returns 3. One optimal final list is [1, 2, 3], with cost |1-2| + |2-2| + |3-1| = 1 + 0 + 2 = 3.
'''

ENTRY = "minimum_edits_to_make_runs_strictly_increasing"


def brute(runs):
    n = len(runs)
    if n <= 1:
        return 0

    # A feasible final list is [1, 2, ..., n], so the optimal cost is at most
    # C = sum(abs(i + 1 - runs[i])). Hence any optimal x_i satisfies
    # 1 <= x_i <= runs[i] + C.
    C = sum(abs(i + 1 - runs[i]) for i in range(n))
    ranges = [range(1, runs[i] + C + 1) for i in range(n)]

    best = None
    for combo in itertools.product(*ranges):
        if all(combo[i] < combo[i + 1] for i in range(n - 1)):
            cost = sum(abs(combo[i] - runs[i]) for i in range(n))
            if best is None or cost < best:
                best = cost
    return best


def gen_small(rng):
    return [
        ([],),
        ([1],),
        ([4],),
        ([1, 2],),
        ([2, 1],),
        ([2, 2],),
        ([1, 1],),
        ([4, 1],),
        ([1, 4],),
        ([2, 3],),
        ([3, 2],),
        ([1, 2, 3],),
        ([3, 2, 1],),
        ([2, 2, 1],),
        ([1, 1, 1],),
        ([2, 1, 3],),
        ([1, 3, 2],),
        ([2, 3, 2],),
        ([1, 2, 2],),
        ([3, 1, 2],),
        ([2, 4, 1],),
        ([1, 4, 2],),
        ([4, 2, 3],),
        ([2, 1, 4],),
        ([3, 2, 4],),
        ([1, 3, 4],),
        ([2, 3, 4],),
        ([4, 3, 2],),
        ([1, 2, 4],),
        ([3, 4, 1],),
        ([2, 2, 3],),
        ([2, 3, 3],),
        ([3, 3, 2],),
        ([1, 4, 3],),
        ([4, 1, 2],),
        ([2, 4, 3],),
        ([3, 1, 4],),
        ([1, 2, 3, 4],),
        ([4, 3, 2, 1],),
        ([2, 2, 2, 2],),
        ([1, 2, 2, 3],),
        ([2, 1, 3, 4],),
        ([3, 1, 2, 4],),
        ([1, 3, 2, 4],),
        ([2, 3, 1, 4],),
        ([4, 2, 3, 1],),
        ([2, 4, 1, 3],),
        ([1, 2, 3, 1],),
        ([3, 2, 1, 2],),
        ([2, 2, 1, 3],),
        ([1, 1, 2, 2],),
        ([2, 1, 2, 1],),
        ([3, 3, 1, 2],),
        ([1, 4, 2, 3],),
        ([2, 4, 3, 1],),
        ([4, 1, 2, 3],),
        ([1, 3, 4, 2],),
        ([2, 1, 4, 3],),
        ([3, 2, 4, 1],),
        ([1, 2, 4, 3],),
        ([4, 3, 1, 2],),
        ([2, 3, 2, 1],),
        ([1, 2, 1, 3],),
        ([3, 1, 3, 2],),
        ([2, 2, 3, 1],),
        ([1, 3, 2, 1],),
        ([2, 1, 3, 2],),
        ([3, 2, 2, 1],),
        ([1, 1, 3, 2],),
        ([2, 3, 3, 2],),
        ([3, 1, 2, 1],),
        ([1, 2, 2, 2],),
        ([2, 2, 2, 1],),
        ([1, 2, 1, 2],),
        ([2, 1, 1, 2],),
        ([1, 3, 1, 2],),
        ([2, 2, 1, 2],),
        ([1, 1, 1, 2],),
        ([2, 2, 2, 3],),
        ([1, 2, 3, 2],),
        ([2, 3, 2, 3],),
        ([3, 2, 3, 2],),
        ([1, 2, 2, 1],),
        ([2, 1, 2, 2],),
        ([1, 2, 1, 1],),
        ([2, 2, 1, 1],),
        ([1, 1, 2, 1],),
        ([2, 1, 1, 1],),
        ([1, 1, 1, 1],),
        ([4, 4, 4, 4],),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        runs = [rng.randint(1, 10 ** 9) for _ in range(n)]
        cases.append((runs,))
    return cases
