import itertools

SPEC = '''
weighted_interval_lane_assignment_with_deadlines(intervals, lanes)

Input:
- intervals: list of tuples (start, end, weight, deadline, mandatory).
  - 0 <= start < end <= 10^9, all integers.
  - weight is a nonnegative integer.
  - deadline is a positive integer.
  - mandatory is 0 or 1.
- lanes: list of tuples (capacity, deadline).
  - capacity is a nonnegative integer.
  - deadline is a positive integer.

Rules:
- Intervals are half-open [start, end). Intervals that touch at an endpoint are non-overlapping.
- An interval may be assigned to a lane only if interval.deadline <= lane.deadline.
- Inside one lane, assigned intervals must be pairwise non-overlapping.
- A lane may receive at most lane.capacity assigned intervals.
- Every mandatory interval must be assigned exactly once. Optional intervals may be assigned at most once.
- Maximize the sum of weights of assigned intervals.
- If the mandatory intervals cannot all be assigned, return (None, None).
- Otherwise return (total_weight, assignment), where assignment is a list of [interval_index, lane_index]
  for every assigned interval, sorted by interval_index. Any optimal assignment is accepted.

Limits:
- 0 <= len(intervals) <= 180.
- 1 <= len(lanes) <= 6.
- 0 <= capacity <= 80.
- Coordinates and deadlines are integers within the ranges above.
- The solution must handle the largest sizes in about one second.

Worked example:
intervals = [(1, 4, 10, 10, 1), (2, 3, 5, 10, 0), (3, 5, 8, 10, 0)]
lanes = [(2, 10), (1, 10)]
returns (23, [[0, 1], [1, 0], [2, 0]])
'''

ENTRY = "weighted_interval_lane_assignment_with_deadlines"

def brute(intervals, lanes):
    n = len(intervals)
    m = len(lanes)
    best_total = None
    best_assignment = None

    for choices in itertools.product(range(m + 1), repeat=n):
        lane_intervals = [[] for _ in range(m)]
        assignment = []
        ok = True

        for i, choice in enumerate(choices):
            start, end, weight, deadline, mandatory = intervals[i]
            if choice == m:
                if mandatory:
                    ok = False
                    break
                continue

            lane = choice
            capacity, lane_deadline = lanes[lane]
            if deadline > lane_deadline:
                ok = False
                break
            lane_intervals[lane].append((start, end))
            assignment.append([i, lane])

        if not ok:
            continue

        for lane in range(m):
            capacity, _ = lanes[lane]
            lst = lane_intervals[lane]
            if len(lst) > capacity:
                ok = False
                break
            lst_sorted = sorted(lst)
            for k in range(1, len(lst_sorted)):
                if lst_sorted[k][0] < lst_sorted[k - 1][1]:
                    ok = False
                    break
            if not ok:
                break

        if not ok:
            continue

        total = sum(intervals[i][2] for i, choice in enumerate(choices) if choice != m)
        if best_total is None or total > best_total:
            best_total = total
            best_assignment = assignment

    if best_total is None:
        return None, None
    return best_total, best_assignment

def gen_small(rng):
    cases = [
        ([], [(1, 10)]),
        ([], [(0, 10)]),
        ([(1, 2, 5, 10, 1)], [(1, 10)]),
        ([(1, 2, 5, 10, 0)], [(1, 10)]),
        ([(1, 2, 5, 10, 0)], [(0, 10)]),
        ([(1, 2, 5, 10, 1)], [(0, 10)]),
        ([(1, 4, 10, 10, 1), (2, 3, 5, 10, 0), (3, 5, 8, 10, 0)], [(2, 10), (1, 10)]),
        ([(1, 4, 10, 10, 1), (2, 3, 5, 10, 0), (3, 5, 8, 10, 0)], [(1, 10), (1, 10)]),
        ([(1, 2, 5, 10, 0), (3, 4, 5, 10, 0)], [(1, 10), (1, 10)]),
        ([(0, 1000000000, 1000, 1000000000, 1)], [(1, 1000000000)]),
        ([(1, 2, 5, 20, 1)], [(1, 10)]),
        ([(1, 2, 5, 10, 1), (2, 3, 7, 10, 0)], [(2, 10)]),
        ([(1, 4, 10, 10, 1), (2, 3, 100, 10, 0)], [(1, 10)]),
        ([(1, 4, 10, 10, 1), (2, 3, 100, 10, 0)], [(2, 10)]),
        ([(1, 4, 10, 10, 1), (2, 3, 100, 10, 0)], [(1, 10), (1, 10)]),
        ([(1, 2, 5, 10, 1), (2, 3, 5, 10, 1)], [(2, 10)]),
        ([(1, 3, 5, 10, 1), (2, 4, 7, 10, 1)], [(1, 10)]),
        ([(1, 2, 5, 10, 1), (1, 2, 9, 10, 1)], [(2, 10)]),
        ([(1, 2, 5, 10, 0), (2, 3, 5, 10, 0), (3, 4, 5, 10, 0)], [(2, 10)]),
        ([(1, 10, 100, 10, 1), (2, 3, 1, 10, 0)], [(1, 10)]),
    ]

    for _ in range(20):
        n = rng.randint(0, 4)
        m = rng.randint(1, 2)
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 5)
            end = start + rng.randint(1, 3)
            weight = rng.randint(0, 20)
            deadline = rng.randint(1, 10)
            mandatory = rng.randint(0, 1)
            intervals.append((start, end, weight, deadline, mandatory))
        lanes = [(rng.randint(0, 2), rng.randint(1, 10)) for _ in range(m)]
        cases.append((intervals, lanes))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(180):
            start = rng.randint(0, 1000)
            end = start + rng.randint(1, 20)
            weight = rng.randint(0, 1000)
            deadline = rng.randint(1, 2000)
            mandatory = 1 if rng.random() < 0.25 else 0
            intervals.append((start, end, weight, deadline, mandatory))
        lanes = [(80, 2000) for _ in range(6)]
        cases.append((intervals, lanes))
    return cases
