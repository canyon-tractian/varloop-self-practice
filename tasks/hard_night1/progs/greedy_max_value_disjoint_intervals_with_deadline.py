import random

SPEC = '''
Given a list of jobs, each job is a tuple (start, end, deadline, weight, key):

- start and end are integers with 0 <= start < end.
- deadline is an integer; a job is feasible only if end <= deadline.
- weight is an int or float.
- key is an integer.

Select a subset of feasible jobs that is pairwise compatible. Two jobs are compatible when their half-open intervals [start, end) do not overlap. Moreover, when selected jobs are ordered by start time, their keys must be strictly increasing: if job A ends at or before job B starts, then A.key < B.key.

Return the maximum total weight of a compatible selected subset. The empty subset is allowed and has total weight 0. If all weights are integers, return an integer; otherwise return a float.

Input size limits: 0 <= len(jobs) <= 4000; start, end, and deadline are integers in [0, 10^9]; weight is an int or float; key is an integer. A correct solution must handle the largest sizes in about a second.

Worked example:
jobs = [
    (0, 2, 10, 5, 1),
    (2, 4, 10, 8, 2),
    (4, 6, 10, 7, 3),
    (1, 3, 10, 100, 0),
]
The best compatible set is jobs 3 and 4: job 3 is [1, 3) with key 0 and weight 100, job 4 is [4, 6) with key 3 and weight 7. They are disjoint, keys increase, and both finish by their deadlines. The maximum total weight is 107.
'''

ENTRY = "greedy_max_value_disjoint_intervals_with_deadline"


def brute(jobs):
    n = len(jobs)
    best = 0
    for mask in range(1, 1 << n):
        selected = []
        for i in range(n):
            if (mask >> i) & 1:
                selected.append(jobs[i])

        ok = True
        for job in selected:
            if job[1] > job[2]:
                ok = False
                break

        if ok:
            arr = sorted(selected, key=lambda job: (job[0], job[1], job[4]))
            for i in range(len(arr)):
                a = arr[i]
                for j in range(i + 1, len(arr)):
                    b = arr[j]
                    if a[1] > b[0]:
                        ok = False
                        break
                    if not (a[4] < b[4]):
                        ok = False
                        break
                if not ok:
                    break

        if ok:
            total = sum(job[3] for job in selected)
            if total > best:
                best = total
    return best


def gen_small(rng):
    cases = [
        ([],),
        ([(0, 1, 5, 10, 1)],),
        ([(0, 2, 1, 10, 1)],),
        ([(0, 2, 5, 10, 1), (2, 4, 5, 20, 2)],),
        ([(0, 2, 5, 10, 2), (2, 4, 5, 20, 1)],),
        ([(0, 2, 5, 10, 1), (1, 3, 5, 20, 2)],),
        ([(0, 2, 5, 10, 1), (2, 4, 5, 20, 1)],),
        ([(0, 2, 5, 10, 1), (2, 4, 5, 20, 2), (4, 6, 5, 30, 3)],),
        ([(0, 2, 5, 10, 3), (2, 4, 5, 20, 2), (4, 6, 5, 30, 1)],),
        ([(0, 2, 5, -5, 1), (2, 4, 5, -10, 2)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 3)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 2)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 3), (6, 8, 5, 5, 4)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 4)],),
        ([(0, 2, 5, 5, 2), (2, 4, 5, 5, 1)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 1)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (2, 4, 5, 7, 3)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 3), (0, 6, 5, 100, 0)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 3), (6, 8, 5, 5, 4), (8, 10, 5, 5, 5)],),
        ([(0, 2, 5, 5, 5), (2, 4, 5, 5, 4), (4, 6, 5, 5, 3), (6, 8, 5, 5, 2), (8, 10, 5, 5, 1)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 3), (6, 8, 5, 5, 4), (8, 10, 5, 5, 5), (10, 12, 5, 5, 6)],),
        ([(0, 2, 5, 5, 1), (2, 4, 5, 5, 2), (4, 6, 5, 5, 3), (6, 8, 5, 5, 4), (8, 10, 5, 5, 5), (10, 12, 5, 5, 6), (12, 14, 5, 5, 7)],),
    ]

    for _ in range(10):
        n = rng.randint(0, 6)
        jobs = []
        for _ in range(n):
            start = rng.randint(0, 10)
            end = start + rng.randint(1, 3)
            deadline = rng.choice([end, end + rng.randint(0, 5), end - 1])
            weight = rng.randint(-3, 9)
            key = rng.randint(0, 3)
            jobs.append((start, end, deadline, weight, key))
        cases.append((jobs,))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        jobs = []
        for _ in range(4000):
            start = rng.randint(0, 20000)
            end = start + rng.randint(1, 50)
            deadline = rng.choice([end, end + rng.randint(0, 1000), end - 1])
            weight = rng.randint(-20, 50)
            key = rng.randint(0, 100)
            jobs.append((start, end, deadline, weight, key))
        cases.append((jobs,))
    return cases
