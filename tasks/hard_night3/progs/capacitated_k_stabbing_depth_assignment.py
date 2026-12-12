import random
import itertools

SPEC = '''
capacitated_k_stabbing_depth_assignment(intervals, nodes)

Assign weighted intervals to capacitated stabbing nodes so that each node serves bounded depth and total assignment cost is minimized.

Signature:
    capacitated_k_stabbing_depth_assignment(intervals, nodes)

Inputs:
    intervals: list of tuples (l, r, w), where l <= r are integer coordinates and w is a nonnegative integer weight.
    nodes: list of tuples (pos, capacity, cost), where pos is an integer coordinate, capacity is a nonnegative integer, and cost is a nonnegative integer.

Rules:
    The depth of every interval is 1. A node stabs an interval iff l <= pos <= r.
    Each interval must be assigned to exactly one node that stabs it.
    A node may be assigned at most capacity intervals.
    The cost of assigning interval i to node j is w_i * cost_j.
    The total cost is the sum over assigned intervals.
    Return the minimum total cost as an integer. Return -1 if no valid assignment exists.

Limits:
    0 <= len(intervals) <= 120
    0 <= len(nodes) <= 40
    Coordinates are integers in [0, 1000].
    Weights, costs, and capacities are integers in [0, 1000].
    The solution must handle the largest sizes in about one second.

Worked example:
    intervals = [(0, 10, 2), (2, 8, 3)]
    nodes = [(5, 1, 10), (5, 1, 20)]
    Both nodes stab both intervals. Assigning interval 2 to node 1 and interval 1 to node 2 costs 3*10 + 2*20 = 70.
    Return 70.
'''

ENTRY = "capacitated_k_stabbing_depth_assignment"


def brute(intervals, nodes):
    n = len(intervals)
    k = len(nodes)
    if n == 0:
        return 0
    if k == 0:
        return -1

    best = None
    for assignment in itertools.product(range(k), repeat=n):
        counts = [0] * k
        total = 0
        ok = True
        for i, j in enumerate(assignment):
            l, r, w = intervals[i]
            pos, capacity, cost = nodes[j]
            if not (l <= pos <= r):
                ok = False
                break
            counts[j] += 1
            if counts[j] > capacity:
                ok = False
                break
            total += w * cost
        if ok:
            if best is None or total < best:
                best = total
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], []),
        ([], [(0, 1, 5)]),
        ([(0, 10, 1)], []),
        ([(0, 10, 1)], [(5, 1, 7)]),
        ([(0, 10, 1)], [(11, 1, 7)]),
        ([(3, 3, 4)], [(3, 1, 9)]),
        ([(0, 10, 2), (2, 8, 3)], [(5, 1, 10), (5, 1, 20)]),
        ([(0, 10, 1), (0, 10, 1)], [(5, 1, 1), (5, 1, 1)]),
        ([(0, 10, 1), (0, 10, 1)], [(5, 0, 1), (5, 1, 1)]),
        ([(0, 10, 1), (0, 10, 1)], [(5, 2, 3)]),
        ([(0, 10, 5), (1, 2, 1)], [(0, 1, 2), (2, 1, 4)]),
        ([(0, 100, 1)], [(0, 1, 100), (100, 1, 100), (50, 1, 1)]),
    ]
    for _ in range(22):
        n = rng.randint(0, 4)
        k = rng.randint(0, 3)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(0, 10)
            intervals.append((l, r, rng.randint(1, 3)))
        nodes = []
        for _ in range(k):
            nodes.append((rng.randint(0, 10), rng.randint(0, 2), rng.randint(0, 4)))
        cases.append((intervals, nodes))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(120):
            intervals.append((0, 100, rng.randint(1, 10)))
        nodes = []
        for _ in range(40):
            nodes.append((rng.randint(0, 100), 5, rng.randint(1, 10)))
        cases.append((intervals, nodes))
    return cases
