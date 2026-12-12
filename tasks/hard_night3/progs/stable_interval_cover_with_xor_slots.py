import random

SPEC = '''
stable_interval_cover_with_xor_slots(jobs, slots, conflicts)

jobs is a list of tuples (start, end, deadline, xor).
slots is a list of tuples (slot_start, slot_end, capacity).
conflicts is a list of pairs (i, j) of job indices that may not be assigned to the same slot.

Every job must be assigned to exactly one slot. A job i may be assigned to slot j iff:
- start_i >= slot_start_j
- end_i <= slot_end_j
- deadline_i <= slot_end_j
- slot j has not already reached capacity
- no already-assigned job in slot j conflicts with job i

The xor load of a slot is the bitwise xor of the xor values of the jobs assigned to it; an empty slot has load 0.
Return a tuple (max_xor_load, assignment), where max_xor_load is the maximum xor load over all slots and assignment[i] is the slot index assigned to job i.
If no assignment exists, return None.
If several assignments attain the minimum possible max_xor_load, any of them is accepted.

Input size limits: n up to 240 jobs, m up to 2 slots, capacity up to 120 per slot, xor weights in [0, 15], deadlines and interval endpoints in [0, 1000]. The largest tests have no conflicts and require all jobs to be assigned. A correct solution must handle the largest tests in about one second.

Worked example:
jobs = [(0, 10, 20, 1), (1, 9, 25, 2), (2, 8, 30, 3)]
slots = [(0, 100, 2), (0, 100, 1)]
conflicts = []
The optimal value is 1: assign job 0 to slot 1 and jobs 1 and 2 to slot 0. Slot loads are 1 and 2 ^ 3 = 1. Return (1, [1, 0, 0]).
'''

ENTRY = "stable_interval_cover_with_xor_slots"

def brute(jobs, slots, conflicts):
    n = len(jobs)
    m = len(slots)
    if n == 0:
        return (0, [])

    allowed = []
    for job in jobs:
        s, e, d, x = job
        lst = []
        for j, (ls, re, cap) in enumerate(slots):
            if s >= ls and e <= re and d <= re and cap > 0:
                lst.append(j)
        allowed.append(lst)

    conf = set()
    for pair in conflicts:
        a, b = pair
        if a == b:
            continue
        conf.add((min(a, b), max(a, b)))

    assign = [-1] * n
    count = [0] * m
    load = [0] * m
    best = [None]
    best_assign = [None]

    def ok_assign(i, j):
        if count[j] >= slots[j][2]:
            return False
        for k in range(i):
            if assign[k] == j and (min(k, i), max(k, i)) in conf:
                return False
        return True

    def rec(i):
        if i == n:
            max_load = max(load) if m else 0
            if best[0] is None or max_load < best[0]:
                best[0] = max_load
                best_assign[0] = assign.copy()
            return
        for j in allowed[i]:
            if not ok_assign(i, j):
                continue
            assign[i] = j
            count[j] += 1
            load[j] ^= jobs[i][3]
            rec(i + 1)
            assign[i] = -1
            count[j] -= 1
            load[j] ^= jobs[i][3]

    rec(0)
    if best[0] is None:
        return None
    return (best[0], best_assign[0])

def gen_small(rng):
    tests = [
        ([], [], []),
        ([], [(0, 10, 2)], []),
        ([(0, 5, 10, 7)], [(0, 10, 1)], []),
        ([(5, 15, 10, 7)], [(0, 10, 1)], []),
        ([(0, 5, 20, 7)], [(0, 10, 1)], []),
        ([(0, 5, 10, 7)], [(0, 10, 0)], []),
        ([(0, 5, 10, 1), (1, 6, 10, 2)], [(0, 10, 2)], []),
        ([(0, 5, 10, 5), (1, 6, 10, 5)], [(0, 10, 2)], []),
        ([(0, 5, 10, 1), (1, 6, 10, 2)], [(0, 10, 2)], [(0, 1)]),
        ([(0, 5, 10, 1), (1, 6, 10, 2)], [(0, 10, 1), (0, 10, 1)], [(0, 1)]),
        ([(0, 5, 10, 1), (1, 6, 10, 2), (2, 7, 10, 3)], [(0, 10, 3)], []),
        ([(0, 5, 10, 1), (1, 6, 10, 2), (2, 7, 10, 3), (3, 8, 10, 4)], [(0, 10, 4)], []),
        ([(0, 5, 10, 1), (1, 6, 10, 2)], [(0, 10, 1), (0, 10, 1)], []),
        ([(0, 5, 10, 15), (1, 6, 10, 15)], [(0, 10, 1), (0, 10, 1)], []),
        ([(0, 5, 10, 8), (1, 6, 10, 9)], [(0, 10, 1), (0, 10, 1)], []),
        ([(0, 5, 10, 0), (1, 6, 10, 0), (2, 7, 10, 0)], [(0, 10, 3)], []),
        ([(2, 8, 10, 1)], [(0, 5, 1)], []),
        ([(5, 6, 10, 1)], [(10, 20, 1)], []),
        ([(0, 5, 10, 15), (1, 6, 10, 15)], [(0, 10, 1), (0, 10, 1)], []),
        ([(0, 5, 10, 7), (1, 6, 10, 8)], [(0, 10, 1), (0, 10, 1)], []),
        ([(0, 5, 10, 4), (1, 6, 10, 4)], [(0, 10, 2)], []),
        ([(0, 5, 10, 6), (1, 6, 10, 3)], [(0, 10, 2)], []),
        ([(0, 5, 10, 9), (1, 6, 10, 9)], [(0, 10, 1), (0, 10, 1)], []),
        ([(0, 5, 10, 1), (1, 6, 10, 2), (2, 7, 10, 3), (3, 8, 10, 4)], [(0, 10, 2), (0, 10, 2)], []),
        ([(0, 5, 10, 2), (1, 6, 10, 2), (2, 7, 10, 2)], [(0, 10, 2), (0, 10, 1)], []),
    ]

    for _ in range(20):
        n = rng.randint(0, 4)
        jobs = []
        for _ in range(n):
            s = rng.randint(0, 8)
            e = s + rng.randint(0, 2)
            d = rng.randint(0, 10)
            x = rng.randint(0, 3)
            jobs.append((s, e, d, x))
        m = rng.choice([1, 2])
        slots = [(0, 10, rng.randint(1, 2)) for _ in range(m)]
        conflicts = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.15:
                    conflicts.append((i, j))
        tests.append((jobs, slots, conflicts))
    return tests

def gen_large(rng):
    tests = []
    for _ in range(3):
        jobs = []
        for _ in range(240):
            s = rng.randint(0, 900)
            e = s + rng.randint(0, 100)
            d = rng.randint(0, 1000)
            x = rng.randint(0, 15)
            jobs.append((s, e, d, x))
        slots = [(0, 1000, 120), (0, 1000, 120)]
        tests.append((jobs, slots, []))
    return tests
