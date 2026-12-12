import random
import itertools

SPEC = '''
scheduled_interval_routing_tournament(jobs, lanes)

jobs is a list of tuples (release, duration, deadline, allowed).
lanes is a list of integers: lanes[l] is the maximum number of jobs lane l may process.
Each job must be assigned to one lane in its allowed list; an empty allowed list makes the job impossible.

Given an assignment a of lane indices, one per job, simulate every lane independently:
- Jobs on a lane are processed in increasing order of (release, job index).
- A job starts at max(release, lane_available_time).
- A job completes at start + duration.
- lane_available_time becomes the completion time.
- A job is feasible only if completion <= deadline.
- A lane is feasible only if the number of jobs assigned to it is <= lanes[lane].

Makespan is the maximum completion time over all jobs; for no jobs it is 0.
The assignment is feasible iff every job is assigned and all lane/deadline constraints hold.
Return the lexicographically smallest feasible assignment (compared elementwise as a list of lane indices) among all assignments with minimal makespan. Return None if no feasible assignment exists.

Input limits: 0 <= len(jobs) <= 18, 1 <= len(lanes) <= 4, release/duration/deadline are integers in [0, 100], duration >= 1, deadline >= 0, lanes[l] >= 1, and allowed is a list of lane indices. The largest cases have 18 jobs, 4 lanes, and allowed sets of size 3. A correct solution must handle the largest cases in about one second.

Worked example:
jobs = [(0, 2, 5, [0, 1]), (1, 3, 6, [0]), (2, 1, 4, [1])]
lanes = [2, 2]
The assignment [1, 0, 1] gives lane 0 processing job 1 from time 1 to 4, lane 1 processing job 0 from 0 to 2 and job 2 from 2 to 3, so makespan is 4. The other feasible assignment [0, 0, 1] has makespan 5. Therefore the return value is [1, 0, 1].
'''

ENTRY = "scheduled_interval_routing_tournament"

def brute(jobs, lanes):
    n = len(jobs)
    if n == 0:
        return []
    for job in jobs:
        if not job[3]:
            return None
    best = None
    for assign in itertools.product(*[tuple(job[3]) for job in jobs]):
        counts = [0] * len(lanes)
        for lane in assign:
            counts[lane] += 1
        if any(counts[lane] > lanes[lane] for lane in range(len(lanes))):
            continue
        completions = [0] * n
        ok = True
        for lane in range(len(lanes)):
            idxs = [i for i in range(n) if assign[i] == lane]
            idxs.sort(key=lambda i: (jobs[i][0], i))
            available = 0
            for i in idxs:
                release, duration, deadline, _ = jobs[i]
                start = max(release, available)
                completion = start + duration
                if completion > deadline:
                    ok = False
                    break
                completions[i] = completion
                available = completion
            if not ok:
                break
        if not ok:
            continue
        candidate = (max(completions), list(assign))
        if best is None or candidate < best:
            best = candidate
    return best[1] if best is not None else None

def gen_small(rng):
    cases = [
        ([], [1]),
        ([(0, 1, 5, [0])], [1]),
        ([(0, 2, 1, [0])], [1]),
        ([(0, 1, 5, [])], [1]),
        ([(0, 1, 5, [0]), (0, 1, 5, [0])], [1]),
        ([(0, 1, 5, [0, 1]), (0, 1, 5, [0, 1])], [1, 1]),
        ([(0, 1, 5, [0, 1])], [1, 1]),
        ([(0, 2, 10, [0]), (0, 1, 10, [0])], [2]),
        ([(5, 1, 3, [0])], [1]),
        ([(100, 1, 100, [0])], [1]),
        ([(100, 1, 101, [0])], [1]),
        ([(0, 100, 100, [0])], [1]),
        ([(0, 1, 10, [0, 1]), (1, 1, 10, [0, 1])], [1, 1]),
        ([(0, 1, 10, [0]), (0, 1, 10, [1])], [1, 1]),
        ([(0, 1, 10, [0]), (0, 1, 10, [0]), (0, 1, 10, [1])], [2, 1]),
        ([(0, 1, 10, [0, 1]), (0, 1, 10, [0, 1]), (0, 1, 10, [0, 1])], [2, 1]),
        ([(0, 1, 10, [0, 1]), (0, 1, 10, [0, 1])], [2, 2]),
        ([(0, 1, 10, [0, 1]), (0, 1, 10, [0, 1])], [1, 1]),
        ([(0, 1, 10, [1]), (0, 1, 10, [0])], [1, 1]),
        ([(0, 1, 10, [0, 1]), (0, 1, 10, [0, 1]), (0, 1, 10, [0, 1])], [1, 1, 1]),
        ([(0, 1, 10, [0, 1]), (0, 1, 10, [0, 1])], [1, 1, 1]),
        ([(2, 1, 2, [0])], [1]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        lane_count = rng.randint(1, 3)
        lanes = [rng.randint(1, 2) for _ in range(lane_count)]
        jobs = []
        for _ in range(n):
            release = rng.randint(0, 3)
            duration = rng.randint(1, 2)
            deadline = rng.randint(release, release + 3)
            size = rng.randint(1, min(2, lane_count))
            allowed = sorted(rng.sample(range(lane_count), size))
            jobs.append((release, duration, deadline, allowed))
        cases.append((jobs, lanes))
    return cases

def gen_large(rng):
    cases = []
    allowed_sets = ([0, 1, 2], [0, 1, 3], [1, 2, 3])
    for case_index in range(3):
        n = 18
        lanes = [18, 18, 18, 18]
        jobs = []
        for i in range(n):
            jobs.append((i % 5, 1, 1000, list(allowed_sets[case_index])))
        cases.append((jobs, lanes))
    return cases
