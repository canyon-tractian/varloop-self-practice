import random
import itertools

SPEC = '''
minimum_weight_matching_in_interval_graph(tasks, required)

Tasks are half-open intervals [start, end). Each task is a tuple
(start, end, weight, capacity), where start < end, weight is a positive integer,
and capacity is a nonnegative integer. Each required interval is a tuple
(start, end), with start < end.

Two tasks are compatible iff their intervals do not overlap:
end_i <= start_j or end_j <= start_i.

A task covers a required interval iff the required interval is contained in the
task: task.start <= req.start and req.end <= task.end. A task may cover at most
capacity required intervals; if it contains more than capacity required
intervals, it covers the first capacity required intervals in index order.

Choose a pairwise-compatible set of tasks that covers as many required
intervals as possible. Among all such sets, minimize the sum of task weights.
Among sets with the same covered count and same total weight, choose the one
whose sorted list of task indices is lexicographically smallest.

Return a tuple (covered_count, total_weight, chosen_indices), where
chosen_indices is a sorted list of task indices.

Input size limits: 0 <= len(tasks) <= 140, 0 <= len(required) <= 140,
coordinates are integers in [0, 1000], weights are integers in [1, 100],
capacities are integers in [0, 3]. A good solution must handle the largest
inputs in about one second.

Worked example:
tasks = [(0, 10, 5, 2), (1, 2, 1, 1), (5, 15, 7, 1)]
required = [(2, 3), (6, 7), (8, 9)]
The first task contains all three required intervals but has capacity 2, so it
covers required indices 0 and 1. It overlaps the third task and the second
task. The best choice is task 0 only.
Return (2, 5, [0]).
'''

ENTRY = "minimum_weight_matching_in_interval_graph"


def brute(tasks, required):
    best_key = (0, 0, ())
    for size in range(len(tasks) + 1):
        for indices in itertools.combinations(range(len(tasks)), size):
            chosen = [tasks[i] for i in indices]
            ok = True
            for i in range(len(chosen)):
                for j in range(i + 1, len(chosen)):
                    a, b = chosen[i], chosen[j]
                    if not (a[1] <= b[0] or b[1] <= a[0]):
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue
            covered = set()
            total_weight = 0
            for task in chosen:
                total_weight += task[2]
                contained = [
                    i for i, req in enumerate(required)
                    if task[0] <= req[0] and req[1] <= task[1]
                ]
                for i in contained[:task[3]]:
                    covered.add(i)
            key = (len(covered), -total_weight, tuple(indices))
            if key > best_key:
                best_key = key
    return (best_key[0], -best_key[1], list(best_key[2]))


def gen_small(rng):
    cases = [
        ([], []),
        ([(0, 5, 3, 1)], []),
        ([(0, 5, 3, 1)], [(1, 2)]),
        ([(0, 5, 3, 1)], [(6, 7)]),
        ([(0, 10, 5, 2), (1, 2, 1, 1), (5, 15, 7, 1)], [(2, 3), (6, 7), (8, 9)]),
        ([(0, 10, 5, 0)], [(2, 3)]),
        ([(0, 10, 5, 1), (0, 10, 5, 1)], [(2, 3)]),
        ([(0, 10, 5, 2), (10, 20, 7, 1)], [(2, 3), (12, 13)]),
        ([(0, 10, 5, 2), (1, 2, 1, 1)], [(2, 3), (4, 5)]),
        ([(0, 10, 5, 2)], [(2, 3), (4, 5), (6, 7)]),
        ([(0, 10, 5, 1)], [(2, 3), (4, 5)]),
        ([(0, 10, 5, 1), (20, 30, 5, 1)], [(2, 3), (22, 23)]),
        ([(0, 10, 5, 1), (5, 15, 5, 1)], [(6, 7)]),
        ([(0, 10, 5, 1), (10, 20, 5, 1)], [(6, 7), (12, 13)]),
        ([(0, 10, 5, 1)], [(0, 10)]),
        ([(0, 10, 5, 1)], [(0, 1), (1, 2), (2, 3)]),
        ([(0, 1, 9, 1), (1, 2, 9, 1)], [(0, 2)]),
        ([(0, 100, 1, 3)], [(10, 20), (30, 40), (50, 60), (70, 80)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 6)
        m = rng.randint(0, 6)
        tasks = []
        for _ in range(n):
            s = rng.randint(0, 20)
            e = s + rng.randint(1, 5)
            tasks.append((s, e, rng.randint(1, 10), rng.randint(0, 2)))
        required = []
        for _ in range(m):
            s = rng.randint(0, 20)
            e = s + rng.randint(1, 5)
            required.append((s, e))
        cases.append((tasks, required))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        tasks = []
        for _ in range(140):
            s = rng.randint(0, 900)
            e = s + rng.randint(1, 100)
            tasks.append((s, e, rng.randint(1, 100), rng.randint(0, 3)))
        required = []
        for _ in range(140):
            s = rng.randint(0, 900)
            e = s + rng.randint(1, 100)
            required.append((s, e))
        cases.append((tasks, required))
    return cases
