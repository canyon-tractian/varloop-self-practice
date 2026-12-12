import itertools
import random

SPEC = '''
minimum_makespan_matching_with_forbidden_pairs(task_times, worker_costs, forbidden)

You are given n left tasks and n right workers. task_times[i] is the processing time of task i. worker_costs[j] is the fixed cost of worker j. A matching assigns each task i to a distinct worker j, i.e. a bijection from tasks to workers. The completion cost of task i assigned to worker j is task_times[i] + worker_costs[j]. The makespan is the maximum completion cost over all assigned tasks.

forbidden is a list of [i, j] pairs, using 0-based indices, meaning task i may not be assigned to worker j.

Return the minimum possible makespan as an integer. If no valid matching exists, return -1.

Input limits: 0 <= n <= 150. task_times[i] is an integer in [1, 10^9]. worker_costs[j] is an integer in [0, 10^9]. forbidden contains at most 1000 valid pairs. The solution must handle the largest inputs in about one second.

Worked example:
task_times = [2, 5, 4]
worker_costs = [1, 3, 2]
forbidden = [[0, 2]]
The optimal assignment is task 0 -> worker 1, task 1 -> worker 0, task 2 -> worker 2, with costs 5, 6, 6. Return 6.
'''

ENTRY = "minimum_makespan_matching_with_forbidden_pairs"


def brute(task_times, worker_costs, forbidden):
    n = len(task_times)
    if n == 0:
        return 0
    forb = {(int(i), int(j)) for i, j in forbidden}
    best = None
    for perm in itertools.permutations(range(n)):
        ok = True
        current = 0
        for i in range(n):
            j = perm[i]
            if (i, j) in forb:
                ok = False
                break
            current = max(current, task_times[i] + worker_costs[j])
        if ok:
            if best is None or current < best:
                best = current
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([7], [2], []),
        ([1, 2], [10, 20], []),
        ([5, 5], [1, 1], []),
        ([1, 2, 3], [3, 2, 1], []),
        ([1, 2], [0, 0], [[0, 0], [0, 1]]),
        ([10 ** 9], [10 ** 9], []),
        ([10 ** 9, 10 ** 9], [10 ** 9, 0], []),
        ([2, 5, 4], [1, 3, 2], [[0, 2]]),
        ([1, 2, 3], [1, 2, 3], [[0, 0], [1, 1], [2, 2]]),
        ([3, 1], [2, 2], [[0, 0]]),
        ([4, 4, 4], [0, 0, 0], [[0, 0], [1, 1], [2, 2]]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 4)
        tt = [rng.randint(1, 5) for _ in range(n)]
        wc = [rng.randint(0, 5) for _ in range(n)]
        forb = []
        for i in range(n):
            for j in range(n):
                if rng.random() < 0.15:
                    forb.append([i, j])
        cases.append((tt, wc, forb))
    return cases


def gen_large(rng):
    cases = []
    n = 150
    for _ in range(3):
        tt = [rng.randint(1, 10 ** 9) for _ in range(n)]
        wc = [rng.randint(0, 10 ** 9) for _ in range(n)]
        forb = set()
        while len(forb) < 300:
            forb.add((rng.randint(0, n - 1), rng.randint(0, n - 1)))
        cases.append((tt, wc, [[i, j] for i, j in forb]))
    return cases
