import itertools
import random

SPEC = '''
online_weight_matching_with_conflict_groups(jobs, machines)

Jobs are presented in arrival order. Each job is a tuple (weight, min_weight, group).
`machines` is a non-negative integer.

Rules:
- Every job belongs to exactly one conflict group; jobs with the same group conflict.
- A job may be selected only if weight >= min_weight.
- At most one job from each conflict group may be selected.
- At most `machines` jobs may be selected.
- Select a subset of jobs maximizing the sum of selected job weights.
- Return a tuple (total_weight, selected_indices), where selected_indices is the sorted list of indices into `jobs`.
- If several subsets achieve the maximum total weight, return the one whose sorted index tuple is lexicographically smallest.

Input size limits:
- len(jobs) <= 300
- machines <= 100
- weight and min_weight are integers in [0, 10^9]
- groups are strings
- The solution must handle the largest inputs in about one second.

Worked example:
jobs = [(10, 5, 'a'), (8, 5, 'b'), (7, 6, 'a'), (9, 8, 'c')]
machines = 2
Returns (19, [0, 3]).
'''

ENTRY = "online_weight_matching_with_conflict_groups"


def brute(jobs, machines):
    n = len(jobs)
    best_total = None
    best_indices = None
    max_size = min(n, machines) if machines >= 0 else 0
    for size in range(0, max_size + 1):
        for combo in itertools.combinations(range(n), size):
            seen = set()
            total = 0
            ok = True
            for i in combo:
                w, t, g = jobs[i]
                if w < t:
                    ok = False
                    break
                if g in seen:
                    ok = False
                    break
                seen.add(g)
                total += w
            if not ok:
                continue
            idxs = tuple(combo)
            if (
                best_total is None
                or total > best_total
                or (total == best_total and idxs < best_indices)
            ):
                best_total = total
                best_indices = idxs
    if best_indices is None:
        return (0, [])
    return (best_total, list(best_indices))


def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 3),
        ([(5, 5, 'g')], 1),
        ([(5, 6, 'g')], 1),
        ([(5, 5, 'g'), (5, 5, 'g')], 1),
        ([(10, 0, 'a'), (10, 0, 'b'), (10, 0, 'c')], 2),
        ([(10, 0, 'a'), (9, 0, 'b'), (8, 0, 'c')], 2),
        ([(1, 10, 'a'), (2, 0, 'b')], 1),
        ([(0, 0, 'a'), (0, 0, 'b')], 2),
        ([(100, 100, 'a')], 1),
        ([(100, 101, 'a')], 1),
        ([(7, 3, 'a'), (7, 3, 'a'), (7, 3, 'b')], 2),
        ([(5, 0, 'a'), (5, 0, 'b'), (5, 0, 'c'), (5, 0, 'd')], 3),
        ([(3, 0, 'a'), (4, 0, 'a'), (5, 0, 'a')], 1),
        ([(2, 1, 'a'), (3, 2, 'b'), (4, 3, 'c')], 3),
        ([(9, 9, 'a'), (8, 8, 'b')], 1),
        ([(6, 0, 'a'), (6, 0, 'b'), (6, 0, 'c')], 1),
        ([(4, 0, 'a'), (4, 0, 'b')], 0),
        ([(1, 0, 'a'), (2, 0, 'b'), (3, 0, 'c'), (4, 0, 'd')], 4),
        ([(5, 5, 'a'), (5, 5, 'b'), (5, 5, 'c')], 2),
    ]
    for _ in range(10):
        n = rng.randint(0, 7)
        m = rng.randint(0, 3)
        jobs = []
        for _ in range(n):
            w = rng.randint(0, 20)
            t = rng.randint(0, 20)
            g = rng.choice(['a', 'b', 'c'])
            jobs.append((w, t, g))
        tuples.append((jobs, m))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 300
        m = 40
        jobs = []
        for _ in range(n):
            w = rng.randint(1, 10 ** 9)
            t = rng.randint(0, w)
            g = 'g%d' % rng.randint(0, 119)
            jobs.append((w, t, g))
        tuples.append((jobs, m))
    return tuples
