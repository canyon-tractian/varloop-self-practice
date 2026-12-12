import itertools

SPEC = '''
minimum_tardiness_job_scheduling(processing_times, deadlines)

You are given n jobs on a single nonpreemptive machine. Each job j has a positive integer processing time processing_times[j] and a nonnegative integer deadline deadlines[j].

Choose a permutation of the jobs to process them one at a time. Let C_j be the time at which job j finishes. The tardiness of job j is:

    T_j = max(0, C_j - deadlines[j])

Return the minimum possible value of max_j(T_j) over all job orders.

Rules:
- processing_times and deadlines have the same length n.
- 0 <= n <= 16.
- 1 <= processing_times[j] <= 8.
- 0 <= deadlines[j] <= 20.
- Jobs are processed in a single nonpreemptive order.
- Return an integer.
- If n == 0, return 0.
- If every job can be finished by its deadline, return 0.
- The solution must handle the largest allowed inputs in about a second.

Worked example:
minimum_tardiness_job_scheduling([2, 1, 3], [2, 2, 4]) == 2
'''

ENTRY = "minimum_tardiness_job_scheduling"

def brute(processing_times, deadlines):
    n = len(processing_times)
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        time = 0
        current_max = 0
        for j in perm:
            time += processing_times[j]
            tardiness = time - deadlines[j]
            if tardiness < 0:
                tardiness = 0
            if tardiness > current_max:
                current_max = tardiness
        if best is None or current_max < best:
            best = current_max
            if best == 0:
                return 0
    return best

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [10]),
        ([5], [3]),
        ([1], [0]),
        ([8], [0]),
        ([1, 1], [0, 0]),
        ([1, 1, 1], [0, 0, 0]),
        ([1, 2], [10, 10]),
        ([5, 5], [5, 5]),
        ([4, 4], [3, 3]),
        ([1, 1, 1], [1, 1, 1]),
        ([2, 2, 2], [1, 1, 1]),
        ([3, 1], [2, 4]),
        ([1, 3], [2, 4]),
        ([2, 3, 4], [3, 3, 3]),
        ([1, 2, 3, 4], [2, 2, 2, 2]),
        ([5, 1, 1], [1, 5, 5]),
        ([1, 5, 1], [5, 1, 5]),
        ([1, 1, 5], [5, 5, 1]),
        ([2, 2, 2, 2], [2, 2, 2, 2]),
        ([1, 1, 1, 1, 1], [5, 5, 5, 5, 5]),
        ([8, 1, 1, 1], [1, 10, 10, 10]),
        ([1, 8, 1, 1], [10, 1, 10, 10]),
        ([1, 1, 8, 1], [10, 10, 1, 10]),
        ([1, 1, 1, 8], [10, 10, 10, 1]),
        ([3, 2, 1], [2, 2, 2]),
        ([1, 2, 3], [2, 2, 2]),
        ([2, 1, 3], [2, 2, 2]),
        ([3, 1, 2], [2, 2, 2]),
        ([2, 3, 1], [2, 2, 2]),
        ([1, 3, 2], [2, 2, 2]),
    ]
    while len(cases) < 40:
        n = rng.randint(0, 5)
        p = [rng.randint(1, 6) for _ in range(n)]
        d = [rng.randint(0, 8) for _ in range(n)]
        cases.append((p, d))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 16
        p = [rng.randint(1, 8) for _ in range(n)]
        d = [rng.randint(0, 20) for _ in range(n)]
        cases.append((p, d))
    return cases
