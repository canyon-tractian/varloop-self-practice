import itertools

SPEC = '''min_max_threshold_room_capacity(rooms, jobs)

rooms is a list of tuples (L, R, capacity, threshold).
jobs is a list of tuples (l, r, demand, threshold).
All intervals satisfy L < R and l < r.

A room i is compatible with job j iff:
  L_i <= l_j and r_j <= R_i and threshold_i <= threshold_j.

We may choose an integer capacity x_i for every room i with 0 <= x_i <= capacity_i.
Job j is satisfied iff the sum of x_i over all rooms compatible with job j is at least demand_j.

Return True if there exist such integer capacities satisfying every job, otherwise return False.
If jobs is empty, return True. If rooms is empty and jobs is nonempty, return False.

Limits: 0 <= len(rooms), len(jobs) <= 2000; intervals lie within [0, 2000];
capacity is 0..2; threshold is 0..4; demand is 0..4.
The solution must handle the largest sizes in about a second.

Worked example:
rooms = [(0, 10, 2, 1), (0, 10, 1, 2)]
jobs = [(0, 10, 2, 2)]
Both rooms are compatible with the job. Choose x = (1, 1); the sum is 2, so the return value is True.
'''

ENTRY = "min_max_threshold_room_capacity"


def brute(rooms, jobs):
    ranges = [range(room[2] + 1) for room in rooms]
    for xs in itertools.product(*ranges):
        satisfied = True
        for job in jobs:
            l, r, demand, jthr = job
            total = 0
            for room, x in zip(rooms, xs):
                L, R, capacity, rthr = room
                if L <= l and r <= R and rthr <= jthr:
                    total += x
            if total < demand:
                satisfied = False
                break
        if satisfied:
            return True
    return False


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 1, 1, 0)]),
        ([(0, 2, 2, 0)], []),
        ([(0, 2, 2, 0)], [(0, 1, 1, 0)]),
        ([(0, 2, 2, 1)], [(0, 1, 1, 0)]),
        ([(0, 2, 2, 0)], [(0, 1, 3, 0)]),
        ([(0, 2, 2, 0)], [(0, 1, 0, 0)]),
        ([(0, 2, 2, 0)], [(1, 3, 1, 0)]),
        ([(0, 2, 2, 0)], [(0, 2, 2, 0)]),
        ([(0, 2, 1, 0), (0, 2, 1, 1)], [(0, 2, 2, 1)]),
        ([(0, 2, 1, 0), (0, 2, 1, 1)], [(0, 2, 3, 1)]),
        ([(0, 2, 2, 0), (0, 2, 2, 1)], [(0, 2, 2, 0)]),
        ([(0, 2, 2, 1), (0, 2, 2, 1)], [(0, 2, 2, 0)]),
        ([(0, 3, 2, 2)], [(1, 2, 2, 2)]),
        ([(0, 3, 1, 2)], [(1, 2, 2, 2)]),
        ([(0, 3, 2, 0), (0, 3, 2, 0)], [(0, 3, 4, 0)]),
        ([(0, 3, 2, 0), (0, 3, 2, 0)], [(0, 3, 5, 0)]),
        ([(0, 3, 0, 0)], [(0, 3, 0, 0)]),
        ([(0, 3, 0, 0)], [(0, 3, 1, 0)]),
        ([(0, 3, 2, 4)], [(0, 3, 2, 4)]),
        ([(0, 3, 2, 4)], [(0, 3, 2, 3)]),
        ([(0, 3, 2, 0)], [(0, 1, 1, 0), (1, 3, 1, 0)]),
        ([(0, 3, 1, 0)], [(0, 1, 1, 0), (1, 3, 1, 0)]),
        ([(0, 3, 2, 1), (0, 3, 2, 2)], [(0, 3, 3, 2)]),
        ([(0, 3, 2, 1), (0, 3, 2, 2)], [(0, 3, 5, 2)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        rooms = []
        for _ in range(n):
            L = rng.randint(0, 2)
            R = L + rng.randint(1, 2)
            rooms.append((L, R, rng.randint(0, 2), rng.randint(0, 2)))
        jobs = []
        for _ in range(m):
            l = rng.randint(0, 2)
            r = l + rng.randint(1, 2)
            jobs.append((l, r, rng.randint(0, 3), rng.randint(0, 2)))
        cases.append((rooms, jobs))
    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        m = 2000
        rooms = [(0, n, rng.randint(0, 2), rng.randint(0, 4)) for _ in range(n)]
        jobs = [(0, n, rng.randint(0, 4), rng.randint(0, 4)) for _ in range(m)]
        cases.append((rooms, jobs))
    return cases
