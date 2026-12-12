import random

SPEC = '''
interval_conflict_delete_order(jobs, capacity)

You are given interval jobs and a per-time-slot capacity.

- Time slots are integers 0, 1, ..., len(capacity) - 1.
- Each job is a half-open interval [l, r), stored as [l, r], with 0 <= l < r <= len(capacity).
- A job occupies exactly 1 unit of capacity during every slot t with l <= t < r.
- capacity[t] is the maximum number of surviving jobs allowed to occupy slot t. capacity[t] is a nonnegative integer.
- You may drop any subset of jobs. Every surviving job must be kept or dropped; dropped jobs are removed entirely.
- The goal is to minimize the number of dropped jobs so that, for every slot t, the number of surviving jobs covering t is at most capacity[t].
- Return the minimum number of jobs that must be dropped as an integer.

Input size limits:
- len(jobs) <= 2000.
- len(capacity) <= 2000.
- 0 <= capacity[t] <= 5.
- 0 <= l < r <= len(capacity).
- The solution must handle the largest sizes in about one second.

Worked example:
jobs = [[0, 2], [1, 3], [0, 1]]
capacity = [1, 1, 1]

Slot coverage:
- job 0 covers slots 0, 1
- job 1 covers slots 1, 2
- job 2 covers slot 0

Keeping jobs 1 and 2 gives slot loads [1, 1, 1], which satisfies capacity. Keeping job 0 with either job 1 or job 2 violates some slot. Therefore the minimum number of jobs to drop is 1.
'''

ENTRY = "interval_conflict_delete_order"


def brute(jobs, capacity):
    n = len(jobs)
    best = n
    for mask in range(1, 1 << n):
        depth = [0] * len(capacity)
        for i in range(n):
            if (mask >> i) & 1:
                l, r = jobs[i]
                for t in range(l, r):
                    depth[t] += 1
        if all(depth[t] <= capacity[t] for t in range(len(capacity))):
            keep = bin(mask).count("1")
            drops = n - keep
            if drops < best:
                best = drops
    return best


def gen_small(rng):
    tuples = [
        ([], []),
        ([], [2, 0, 1]),
        ([[0, 1]], [1]),
        ([[0, 1]], [0]),
        ([[0, 2]], [1, 1]),
        ([[0, 2]], [0, 1]),
        ([[0, 2], [1, 3]], [1, 1, 1]),
        ([[0, 2], [1, 3], [0, 1]], [1, 1, 1]),
        ([[0, 1], [0, 1]], [1]),
        ([[0, 1], [0, 1]], [2]),
        ([[0, 2], [0, 2]], [1, 1]),
        ([[0, 3], [0, 1], [1, 2], [2, 3]], [1, 1, 1]),
        ([[0, 2], [1, 2], [0, 1]], [1, 1]),
        ([[0, 1], [0, 1], [0, 1]], [2]),
        ([[0, 2], [0, 2], [0, 2]], [1, 2]),
        ([[0, 2], [1, 3], [2, 3]], [1, 1, 1]),
        ([[0, 1], [1, 2], [0, 2]], [1, 1]),
        ([[0, 2], [0, 2], [0, 2], [0, 2]], [2, 2]),
        ([[0, 1], [0, 1], [0, 1], [0, 1]], [1]),
        ([[0, 2], [1, 2], [0, 2]], [1, 1]),
        ([[0, 1], [1, 2], [2, 3]], [1, 1, 1]),
        ([[0, 3], [0, 3]], [1, 1, 1]),
        ([[0, 2], [1, 3], [0, 3]], [1, 1, 1]),
        ([[0, 2], [1, 2], [0, 2], [1, 2]], [1, 1]),
        ([[0, 2], [0, 2], [1, 2]], [1, 1]),
    ]
    for _ in range(18):
        T = rng.randint(1, 3)
        n = rng.randint(0, 5)
        jobs = []
        for _ in range(n):
            l = rng.randint(0, T - 1)
            r = rng.randint(l + 1, T)
            jobs.append([l, r])
        capacity = [rng.randint(0, 2) for _ in range(T)]
        tuples.append((jobs, capacity))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        T = 1500
        n = 1500
        jobs = []
        for _ in range(n):
            l = rng.randint(0, T - 1)
            r = rng.randint(l + 1, T)
            jobs.append([l, r])
        capacity = [rng.randint(1, 2) for _ in range(T)]
        tuples.append((jobs, capacity))
    return tuples
