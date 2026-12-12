import random

SPEC = r'''
minimum_feedback_cost_interval_schedule(intervals, types, caps)

You are given n candidate intervals. Each interval is a tuple
(start, end, reward, cost), where start and end are integers with
0 <= start < end <= 10^9, and reward and cost are nonnegative integers
<= 10^9. Each interval also has a type: types[i] is an integer in
[0, len(caps) - 1]. caps is a list of k nonnegative integers.

Choose a subset of intervals to accept such that:
1. Accepted intervals are pairwise non-overlapping: for any two accepted
   intervals, one ends at or before the other starts.
2. For every type t, the number of accepted intervals of type t is at
   most caps[t].

Among all feasible accepted sets, maximize the sum of rewards. Among
those, minimize the sum of costs. Among those, choose the lexicographically
smallest sorted tuple of 0-based accepted indices.

Return a tuple (max_reward, min_cost, chosen), where chosen is a list of
0-based indices in increasing order. The empty schedule is always feasible
and returns (0, 0, []).

Input limits: n <= 1500, k <= 3, 0 <= caps[i] <= 3, and the largest
inputs must be solved in about one second.

Worked example:
intervals = [(0, 10, 5, 2), (5, 15, 7, 1), (10, 20, 6, 3), (15, 25, 8, 4)]
types = [0, 0, 1, 1]
caps = [1, 1]
returns (15, 5, [1, 3])
'''

ENTRY = "minimum_feedback_cost_interval_schedule"


def brute(intervals, types, caps):
    n = len(intervals)
    best = None  # (key, chosen_tuple), key = (-reward, cost, chosen_tuple)
    for mask in range(1, 1 << n):
        idxs = [i for i in range(n) if (mask >> i) & 1]

        counts = [0] * len(caps)
        ok = True
        for i in idxs:
            t = types[i]
            counts[t] += 1
            if counts[t] > caps[t]:
                ok = False
                break
        if not ok:
            continue

        items = [intervals[i] for i in idxs]
        order = sorted(range(len(idxs)), key=lambda j: (items[j][0], items[j][1], idxs[j]))
        max_end = None
        for j in order:
            s, e = items[j][0], items[j][1]
            if max_end is not None and s < max_end:
                ok = False
                break
            if max_end is None or e > max_end:
                max_end = e
        if not ok:
            continue

        reward = 0
        cost = 0
        for i in idxs:
            reward += intervals[i][2]
            cost += intervals[i][3]

        chosen = tuple(sorted(idxs))
        key = (-reward, cost, chosen)
        if best is None or key < best[0]:
            best = (key, chosen)

    if best is None:
        return (0, 0, [])
    key, chosen = best
    return (-key[0], key[1], list(chosen))


def gen_small(rng):
    cases = [
        ([], [], []),
        ([(0, 10, 5, 2)], [0], [1]),
        ([(0, 10, 5, 2), (5, 15, 5, 2)], [0, 0], [1]),
        ([(0, 10, 5, 2), (10, 20, 5, 2)], [0, 0], [1]),
        ([(0, 10, 5, 2), (10, 20, 5, 2)], [0, 1], [1, 1]),
        ([(0, 10, 5, 2), (0, 10, 5, 2)], [0, 0], [1]),
        ([(0, 10, 0, 0), (0, 10, 0, 0)], [0, 0], [0]),
        ([(0, 10, 10, 1), (5, 15, 9, 1), (10, 20, 8, 1)], [0, 0, 0], [2]),
        ([(0, 10, 5, 2), (10, 20, 5, 2), (20, 30, 5, 2)], [0, 0, 0], [2]),
        ([(0, 10, 5, 2), (0, 10, 5, 3)], [0, 0], [1]),
        ([(0, 10, 5, 2), (0, 10, 5, 2), (0, 10, 5, 2)], [0, 0, 0], [1]),
        ([(0, 10, 5, 2), (10, 20, 5, 2)], [0, 0], [0]),
    ]
    for _ in range(22):
        n = rng.randint(0, 6)
        k = rng.randint(1, 3)
        caps = [rng.randint(0, 2) for _ in range(k)]
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 5)
            e = s + rng.randint(1, 4)
            r = rng.choice([0, 1, 5, 10])
            c = rng.choice([0, 1, 3, 7])
            intervals.append((s, e, r, c))
        types = [rng.randint(0, k - 1) for _ in range(n)]
        cases.append((intervals, types, caps))
    return cases


def gen_large(rng):
    cases = []
    cap_options = [[2, 2, 2], [3, 2, 1], [1, 3, 2]]
    for caps in cap_options:
        n = 1500
        k = 3
        intervals = []
        for _ in range(n):
            s = rng.randint(0, 2000)
            e = s + rng.randint(1, 80)
            r = rng.randint(1, 100)
            c = rng.randint(1, 50)
            intervals.append((s, e, r, c))
        types = [rng.randint(0, k - 1) for _ in range(n)]
        cases.append((intervals, types, caps))
    return cases
