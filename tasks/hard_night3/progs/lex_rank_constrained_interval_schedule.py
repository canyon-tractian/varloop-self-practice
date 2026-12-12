SPEC = '''
lex_rank_constrained_interval_schedule(intervals, constraints)

intervals is a list of n tuples (start, end, weight, deadline). Each interval satisfies start < end.
constraints is a list of k ordered pairs (i, j), meaning interval i must be scheduled before interval j.
k = len(constraints).

A schedule is a list of interval indices in chronological order. It is feasible when:
1. Every selected interval i satisfies end_i <= deadline_i.
2. Selected intervals are pairwise non-overlapping: when sorted by start, each next interval starts at or after the previous interval ends.
3. For every constraint (i, j), if both i and j are selected, then i appears before j in the schedule.

The empty schedule is always feasible.

Choose a feasible schedule that maximizes the sum of selected weights. Among all schedules with that maximum weight, choose the lexicographically smallest schedule list, comparing lists element by element; a shorter list that is a prefix of another list is smaller.

Return the chosen schedule as a list of interval indices in schedule order.

Input size limits: n <= 2000, k <= 100, times and deadlines are integers up to 10^9, weights are integers up to 10^9. A correct solution must handle the largest inputs in about one second.

Worked example:
intervals = [(0, 10, 5, 10), (0, 10, 5, 10), (20, 30, 7, 30)]
constraints = []
Return [0, 2]. Intervals 0 and 1 overlap, so only one can be chosen; choosing interval 0 gives weight 5 and, together with interval 2, total weight 12. The lexicographically smaller weight-12 schedule is [0, 2].
'''

ENTRY = "lex_rank_constrained_interval_schedule"

def brute(intervals, constraints):
    n = len(intervals)
    best_weight = None
    best_schedule = None
    for mask in range(1, 1 << n):
        chosen = [i for i in range(n) if (mask >> i) & 1]
        schedule = sorted(chosen, key=lambda i: (intervals[i][0], intervals[i][1], i))
        ok = True
        previous_end = None
        for i in schedule:
            start, end, weight, deadline = intervals[i]
            if end > deadline:
                ok = False
                break
            if previous_end is not None and start < previous_end:
                ok = False
                break
            previous_end = end
        if not ok:
            continue
        position = {i: idx for idx, i in enumerate(schedule)}
        for pair in constraints:
            i, j = pair
            if i in position and j in position and position[i] >= position[j]:
                ok = False
                break
        if not ok:
            continue
        weight = sum(intervals[i][2] for i in chosen)
        schedule_tuple = tuple(schedule)
        if (
            best_weight is None
            or weight > best_weight
            or (weight == best_weight and schedule_tuple < best_schedule)
        ):
            best_weight = weight
            best_schedule = schedule_tuple
    if best_schedule is None:
        return []
    return list(best_schedule)

def gen_small(rng):
    small = [
        ([], []),
        ([(0, 1, 1, 1)], []),
        ([(0, 10, 5, 10), (0, 10, 5, 10)], []),
        ([(0, 10, 5, 10), (0, 10, 5, 10), (20, 30, 7, 30)], []),
        ([(0, 5, 1, 10), (5, 10, 1, 10), (5, 10, 2, 10)], []),
        ([(0, 10, 1, 5)], []),
        ([(0, 5, 1, 5)], []),
        ([(0, 10, 1, 10), (5, 15, 2, 20)], []),
        ([(0, 10, 1, 10), (5, 15, 2, 20)], [(0, 1)]),
        ([(0, 5, 1, 10), (5, 10, 2, 10)], [(1, 0)]),
        ([(0, 5, 1, 10), (5, 10, 2, 10)], [(0, 1)]),
        ([(0, 5, 1, 10), (5, 10, 2, 10), (10, 15, 3, 15)], [(0, 2)]),
        ([(0, 5, 1, 10), (5, 10, 2, 10), (10, 15, 3, 15)], [(2, 0)]),
        ([(0, 5, 1, 10), (5, 10, 2, 10), (10, 15, 3, 15)], [(0, 2), (2, 0)]),
        ([(0, 5, 3, 10), (5, 10, 3, 10), (10, 15, 3, 10)], [(0, 2)]),
    ]
    for _ in range(25):
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 20)
            length = rng.randint(1, 5)
            end = start + length
            weight = rng.randint(0, 10)
            deadline = rng.randint(0, end + 3)
            intervals.append((start, end, weight, deadline))
        constraints = []
        for _ in range(rng.randint(0, 2)):
            if n >= 2:
                i, j = rng.sample(range(n), 2)
                constraints.append((i, j))
        small.append((intervals, constraints))
    return small

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 10 ** 9 - 10 ** 6)
            end = start + rng.randint(1, 10 ** 6)
            weight = rng.randint(0, 10 ** 9)
            deadline = rng.randint(0, 10 ** 9)
            intervals.append((start, end, weight, deadline))
        constraints = []
        seen = set()
        while len(constraints) < 100:
            i, j = rng.sample(range(n), 2)
            pair = (i, j)
            if pair not in seen:
                seen.add(pair)
                constraints.append(pair)
        cases.append((intervals, constraints))
    return cases
