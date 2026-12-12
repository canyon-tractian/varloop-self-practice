import itertools

SPEC = '''
online_interval_priority_queue_slack(jobs, capacity, slack)

jobs is a list of (start, end, priority) tuples in arrival order.
- start and end are integers with start < end.
- Intervals are half-open: [start, end). Two intervals overlap iff start_i < end_j and start_j < end_i.
- Touching endpoints do not overlap.
- priority is a positive integer.
- capacity is always 1 in the tests.
- slack is an integer 0 <= slack <= len(jobs), the maximum number of jobs that may be admitted.

Return an integer: the maximum possible sum of priorities over a set of jobs that (a) contains at most slack jobs and (b) has at most capacity overlapping jobs at any time.

Input size limits: len(jobs) is at most 1600, slack is at most 40, start/end are at most 10^9, and priorities are at most 10^6. A correct solution must handle the largest inputs in about a second.

Worked example:
jobs = [(0, 10, 5), (5, 15, 10), (10, 20, 7)], capacity = 1, slack = 2
The best non-overlapping set is jobs 0 and 2, with total priority 5 + 7 = 12.
Return 12.
'''

ENTRY = "online_interval_priority_queue_slack"


def brute(jobs, capacity, slack):
    n = len(jobs)
    best = 0

    def capacity_ok(idxs):
        events = []
        for i in idxs:
            s, e, _ = jobs[i]
            events.append((s, 1))
            events.append((e, -1))
        events.sort(key=lambda item: (item[0], item[1]))
        cur = 0
        peak = 0
        for _, delta in events:
            cur += delta
            if cur > peak:
                peak = cur
        return peak <= capacity

    for size in range(0, min(slack, n) + 1):
        for idxs in itertools.combinations(range(n), size):
            if capacity_ok(idxs):
                total = sum(jobs[i][2] for i in idxs)
                if total > best:
                    best = total
    return best


def gen_small(rng):
    tuples = [
        ([], 1, 0),
        ([], 1, 5),
        ([(0, 10, 5)], 1, 0),
        ([(0, 10, 5)], 1, 1),
        ([(0, 10, 5)], 1, 2),
        ([(0, 10, 5), (5, 15, 10)], 1, 1),
        ([(0, 10, 5), (5, 15, 10)], 1, 2),
        ([(0, 10, 5), (10, 20, 7)], 1, 1),
        ([(0, 10, 5), (10, 20, 7)], 1, 2),
        ([(0, 10, 5), (10, 20, 7), (20, 30, 3)], 1, 2),
        ([(0, 10, 5), (10, 20, 7), (20, 30, 3)], 1, 3),
        ([(0, 10, 5), (5, 15, 10), (10, 20, 7)], 1, 2),
        ([(0, 10, 5), (10, 20, 7), (20, 30, 9)], 1, 2),
        ([(0, 10, 5), (10, 20, 7), (20, 30, 9)], 1, 3),
        ([(0, 10, 5), (10, 20, 7), (20, 30, 9)], 1, 1),
        ([(0, 10, 5), (10, 20, 7), (20, 30, 9)], 1, 0),
        ([(0, 10, 100), (5, 15, 1)], 1, 1),
        ([(0, 10, 1), (5, 15, 100)], 1, 1),
        ([(0, 10, 5), (10, 20, 5)], 1, 2),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5)], 1, 2),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5)], 1, 3),
        ([(0, 10, 5), (5, 15, 5), (10, 20, 5)], 1, 2),
        ([(0, 10, 5), (5, 15, 5), (10, 20, 5)], 1, 3),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5), (30, 40, 5)], 1, 2),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5), (30, 40, 5)], 1, 3),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5), (30, 40, 5)], 1, 4),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5), (30, 40, 5)], 1, 5),
        ([(0, 10, 5), (10, 20, 5), (20, 30, 5), (30, 40, 5)], 1, 1),
        ([(10**9, 10**9 + 10, 100)], 1, 1),
        ([(0, 10**9, 100), (5, 15, 1)], 1, 1),
    ]

    for _ in range(20):
        n = rng.randint(0, 5)
        jobs = []
        for _ in range(n):
            s = rng.randint(0, 10)
            e = s + rng.randint(1, 5)
            p = rng.randint(1, 20)
            jobs.append((s, e, p))
        slack = rng.randint(0, n + 1)
        tuples.append((jobs, 1, slack))

    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1600
        slack = 40
        jobs = []
        for _ in range(n):
            s = rng.randint(0, 5000)
            e = s + rng.randint(1, 50)
            p = rng.randint(1, 100)
            jobs.append((s, e, p))
        tuples.append((jobs, 1, slack))
    return tuples
