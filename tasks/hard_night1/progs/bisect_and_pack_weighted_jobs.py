import random

SPEC = '''
bisect_and_pack_weighted_jobs(jobs, incompatible, days)

Task:
Given jobs with integer start/end day indices and weights, and a list of incompatible job pairs, return the smallest integer daily load capacity that can host all jobs.

Input:
- jobs: list of tuples (start, end, weight). start and end are integer day indices in [0, days - 1], with start <= end. weight is a non-negative integer. A job is active on every day d such that start <= d <= end.
- incompatible: list of pairs (i, j), where i and j are distinct zero-based job indices. Jobs i and j may not both be active on the same day.
- days: integer number of days.

Return:
- The smallest integer capacity C >= 0 such that:
  1. For every day d in [0, days - 1], the sum of weights of jobs active on d is <= C.
  2. No incompatible pair (i, j) is active on the same day.
- If no such capacity exists, return -1.

Rules:
- Every job must be active on its full interval.
- Capacity is a single integer shared by all days.
- Incompatible pairs may not share any day.
- Indices in incompatible are valid job indices.

Input size limits:
- 0 <= len(jobs) <= 5000
- 1 <= days <= 8000
- 0 <= weight <= 100
- 0 <= len(incompatible) <= 300
- The solution must handle the largest sizes in about a second.

Worked example:
jobs = [(0, 1, 4), (1, 2, 6), (2, 3, 2)]
incompatible = [(0, 2)]
days = 4

Job 0 is active on days 0-1 with weight 4.
Job 1 is active on days 1-2 with weight 6.
Job 2 is active on days 2-3 with weight 2.

Day loads:
day 0: 4
day 1: 4 + 6 = 10
day 2: 6 + 2 = 8
day 3: 2

Incompatible pair (0, 2) is never active on the same day.
The smallest valid capacity is 10, so the function returns 10.
'''

ENTRY = "bisect_and_pack_weighted_jobs"

def brute(jobs, incompatible, days):
    def feasible(capacity):
        load = [0] * days
        active = [[] for _ in range(days)]
        for idx, (start, end, weight) in enumerate(jobs):
            for day in range(start, end + 1):
                load[day] += weight
                active[day].append(idx)
        for day in range(days):
            if load[day] > capacity:
                return False
            active_set = set(active[day])
            for i, j in incompatible:
                if i in active_set and j in active_set:
                    return False
        return True

    max_possible = sum(weight for _, _, weight in jobs)
    for capacity in range(0, max_possible + 1):
        if feasible(capacity):
            return capacity
    return -1

def gen_small(rng):
    cases = [
        ([], [], 3),
        ([(0, 0, 5)], [], 1),
        ([(1, 2, 7)], [], 4),
        ([(0, 1, 3), (0, 1, 4)], [], 2),
        ([(0, 0, 5), (1, 1, 6)], [], 2),
        ([(0, 1, 5), (0, 1, 5)], [], 2),
        ([(0, 1, 0), (0, 1, 0)], [], 2),
        ([(0, 2, 100)], [], 3),
        ([(0, 1, 1), (0, 1, 1)], [(0, 1)], 2),
        ([(0, 0, 1), (1, 1, 1)], [(0, 1)], 2),
        ([(0, 2, 2), (1, 3, 3)], [(0, 1)], 4),
        ([(0, 1, 2), (1, 2, 2)], [(0, 1)], 3),
        ([(0, 0, 8), (1, 2, 9)], [(0, 1)], 3),
        ([(2, 2, 9)], [], 5),
        ([(0, 2, 1), (0, 2, 2), (0, 2, 3)], [], 3),
        ([(0, 1, 2), (1, 2, 3), (2, 3, 4)], [], 4),
        ([(0, 0, 8), (2, 2, 9)], [(0, 1)], 3),
        ([(0, 1, 4), (0, 1, 4)], [], 2),
        ([(0, 1, 0), (0, 1, 5)], [], 2),
        ([(0, 3, 6), (1, 1, 1), (2, 2, 2)], [], 4),
        ([(0, 2, 10), (0, 2, 20), (0, 2, 30)], [(0, 1)], 3),
    ]
    for _ in range(15):
        days = rng.randint(1, 4)
        n = rng.randint(0, 4)
        jobs = []
        for _ in range(n):
            start = rng.randint(0, days - 1)
            end = rng.randint(start, days - 1)
            weight = rng.choice([0, 1, 5, 10, 50, 100])
            jobs.append((start, end, weight))
        incompatible = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.15:
                    incompatible.append((i, j))
        cases.append((jobs, incompatible, days))
    return cases

def gen_large(rng):
    cases = []

    days = 8000
    jobs = [(0, 10, 100) for _ in range(4500)]
    for _ in range(500):
        start = rng.randint(100, days - 10)
        end = min(days - 1, start + rng.randint(0, 5))
        jobs.append((start, end, rng.randint(1, 100)))
    cases.append((jobs, [], days))

    days = 8000
    jobs = [(0, 10, 100) for _ in range(4500)]
    for _ in range(500):
        start = rng.randint(100, days - 10)
        end = min(days - 1, start + rng.randint(0, 5))
        jobs.append((start, end, rng.randint(1, 100)))
    cases.append((jobs, [(0, 1)], days))

    days = 8000
    jobs = [(0, 20, 100) for _ in range(4000)]
    for _ in range(1000):
        start = rng.randint(100, days - 10)
        end = min(days - 1, start + rng.randint(0, 5))
        jobs.append((start, end, rng.randint(1, 100)))
    incompatible = [(0, 4000)]
    cases.append((jobs, incompatible, days))

    return cases
