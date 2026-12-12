import random
import itertools

SPEC = '''
resource_constrained_weighted_interval_scheduling(jobs, cap_a, cap_b)

jobs is a list of tuples (start, end, profit, a, b). A job occupies days start, start+1, ..., end-1.
cap_a and cap_b are lists of length T (the number of days), giving the maximum number of resource-A and resource-B units that may be used on each day.
For every day d, the sum of a over selected jobs covering d must be at most cap_a[d], and the sum of b over selected jobs covering d must be at most cap_b[d].
Choose any subset of jobs to maximize the sum of their profits. Return the maximum total profit as an integer (0 if no job can be selected).

Input limits: 0 <= T <= 8, 0 <= len(jobs) <= 25, 0 <= start < end <= T, 0 <= profit <= 100, 0 <= a,b <= 2, 0 <= cap_a[d], cap_b[d] <= 1.
The largest inputs have T = 8 and len(jobs) = 25; a correct solution must finish all such inputs in about a second.

Worked example:
jobs = [(0, 1, 10, 1, 1), (0, 1, 8, 1, 0), (1, 2, 7, 0, 1)]
cap_a = [1, 1]
cap_b = [1, 1]
Return 17: select job 0 on day 0 and job 2 on day 1.
'''

ENTRY = "resource_constrained_weighted_interval_scheduling"

def brute(jobs, cap_a, cap_b):
    n = len(jobs)
    T = len(cap_a)
    best = 0
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            used_a = [0] * T
            used_b = [0] * T
            ok = True
            profit = 0
            for i in idxs:
                start, end, p, a, b = jobs[i]
                for d in range(start, end):
                    used_a[d] += a
                    used_b[d] += b
                profit += p
            for d in range(T):
                if used_a[d] > cap_a[d] or used_b[d] > cap_b[d]:
                    ok = False
                    break
            if ok and profit > best:
                best = profit
    return best

def gen_small(rng):
    cases = [
        ([], [0, 0], [0, 0]),
        ([(0, 1, 5, 1, 1)], [1, 1], [1, 1]),
        ([(0, 1, 5, 2, 1)], [1, 1], [1, 1]),
        ([(0, 1, 5, 1, 2)], [1, 1], [1, 1]),
        ([(0, 1, 5, 1, 1), (0, 1, 5, 1, 1)], [1, 1], [1, 1]),
        ([(0, 1, 0, 1, 1)], [1, 1], [1, 1]),
        ([(0, 2, 10, 1, 1)], [1, 1], [1, 1]),
        ([(0, 2, 10, 1, 1), (1, 2, 9, 1, 1)], [1, 1], [1, 1]),
        ([(0, 1, 3, 0, 0), (0, 1, 4, 0, 0)], [0, 0], [0, 0]),
        ([(0, 1, 7, 1, 0), (0, 1, 6, 0, 1)], [1, 1], [1, 1]),
    ]
    while len(cases) < 25:
        T = rng.randint(1, 3)
        n = rng.randint(0, 6)
        cap_a = [rng.randint(0, 1) for _ in range(T)]
        cap_b = [rng.randint(0, 1) for _ in range(T)]
        jobs = []
        for _ in range(n):
            start = rng.randint(0, T - 1)
            end = rng.randint(start + 1, T)
            profit = rng.randint(0, 20)
            a = rng.randint(0, 1)
            b = rng.randint(0, 1)
            jobs.append((start, end, profit, a, b))
        cases.append((jobs, cap_a, cap_b))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        T = 8
        n = 25
        cap_a = [rng.randint(0, 1) for _ in range(T)]
        cap_b = [rng.randint(0, 1) for _ in range(T)]
        jobs = []
        for i in range(n):
            day = i % T
            jobs.append((day, day + 1, rng.randint(1, 100), rng.randint(0, 1), rng.randint(0, 1)))
        cases.append((jobs, cap_a, cap_b))
    return cases
