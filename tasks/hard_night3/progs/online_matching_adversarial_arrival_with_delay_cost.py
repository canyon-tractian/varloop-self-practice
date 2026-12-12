import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
online_matching_adversarial_arrival_with_delay_cost(n, m, edges, arrival_order, deletion_cost) -> int

You are given a bipartite graph with left vertices 0..n-1 and right vertices 0..m-1.
edges is a list of [left, right] pairs, with no duplicate edges.
arrival_order is a list of [side, index] pairs, where side is 0 for a left vertex and 1 for a right vertex.
arrival_order contains every vertex exactly once; the arrival time of a vertex is its position in arrival_order, starting at 0.

A matching is a set of edges with no shared left or right endpoint.
The delay cost of a matched edge is the absolute difference between the arrival times of its two endpoints.
Every unmatched vertex costs deletion_cost.
The arrival order is adversarial. The algorithm may match a vertex only after it has arrived and may wait; the cost of a matching is determined only by that matching.
Return the minimum total cost over all matchings: sum of delay costs of matched edges plus deletion_cost times the number of unmatched vertices.

Limits: 0 <= n, m <= 70; 0 <= len(edges) <= 2500; len(arrival_order) == n + m; 0 <= deletion_cost <= 1000.
The solution must handle the largest sizes in about a second.

Worked example:
online_matching_adversarial_arrival_with_delay_cost(
    2, 2,
    [[0, 0], [0, 1], [1, 0], [1, 1]],
    [[0, 0], [1, 0], [0, 1], [1, 1]],
    5
)
returns 2.
Here arrival times are left0=0, right0=1, left1=2, right1=3.
Matching (left0,right0) cost 1 and (left1,right1) cost 1 gives total cost 2; all other matchings cost more.
'''

ENTRY = "online_matching_adversarial_arrival_with_delay_cost"


def brute(n, m, edges, arrival_order, deletion_cost):
    at = {}
    for t, item in enumerate(arrival_order):
        side, idx = item[0], item[1]
        at[(side, idx)] = t

    edge_list = [(int(l), int(r)) for l, r in edges]
    used_l = [False] * n
    used_r = [False] * m
    best = None

    def rec(i, cost):
        nonlocal best
        if i == len(edge_list):
            matched_l = sum(1 for x in used_l if x)
            matched_r = sum(1 for x in used_r if x)
            unmatched = (n - matched_l) + (m - matched_r)
            total = cost + deletion_cost * unmatched
            if best is None or total < best:
                best = total
            return

        l, r = edge_list[i]
        rec(i + 1, cost)
        if not used_l[l] and not used_r[r]:
            used_l[l] = True
            used_r[r] = True
            rec(i + 1, cost + abs(at[(0, l)] - at[(1, r)]))
            used_l[l] = False
            used_r[r] = False

    rec(0, 0)
    return best


def gen_small(rng):
    return [
        (0, 0, [], [], 0),
        (0, 1, [], [[1, 0]], 5),
        (1, 0, [], [[0, 0]], 7),
        (1, 1, [[0, 0]], [[0, 0], [1, 0]], 2),
        (1, 1, [[0, 0]], [[0, 0], [1, 0]], 0),
        (1, 1, [], [[0, 0], [1, 0]], 3),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [1, 0], [0, 1], [1, 1]], 1),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [1, 0], [0, 1], [1, 1]], 10),
        (2, 2, [[0, 0], [0, 1], [1, 0], [1, 1]], [[0, 0], [1, 0], [0, 1], [1, 1]], 5),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [0, 1], [1, 0], [1, 1]], 0),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [0, 1], [1, 0], [1, 1]], 100),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [1, 0], [1, 1], [0, 1]], 0),
        (3, 3, [[0, 0], [1, 1], [2, 2]], [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2]], 0),
        (3, 3, [[0, 0], [1, 1], [2, 2]], [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2]], 100),
        (2, 3, [[0, 0], [0, 1], [1, 2]], [[0, 0], [1, 0], [1, 1], [0, 1], [1, 2]], 4),
        (2, 3, [[0, 0], [0, 1], [1, 2]], [[0, 0], [1, 0], [1, 1], [0, 1], [1, 2]], 0),
        (3, 2, [[0, 0], [1, 0], [2, 1]], [[0, 0], [0, 1], [1, 0], [0, 2], [1, 1]], 0),
        (2, 2, [[0, 0], [1, 1], [0, 1], [1, 0]], [[0, 0], [1, 0], [0, 1], [1, 1]], 1),
        (2, 2, [[0, 0], [1, 1], [0, 1], [1, 0]], [[0, 0], [1, 0], [0, 1], [1, 1]], 100),
        (1, 2, [[0, 0], [0, 1]], [[0, 0], [1, 0], [1, 1]], 0),
        (1, 2, [[0, 0], [0, 1]], [[0, 0], [1, 0], [1, 1]], 5),
        (2, 1, [[0, 0], [1, 0]], [[0, 0], [0, 1], [1, 0]], 0),
        (2, 1, [[0, 0], [1, 0]], [[0, 0], [0, 1], [1, 0]], 5),
        (3, 3, [[0, 0], [1, 1], [2, 2], [0, 1], [1, 0]], [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2]], 2),
        (3, 3, [[0, 0], [1, 1], [2, 2], [0, 1], [1, 0]], [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2]], 100),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [1, 0], [0, 1], [1, 1]], 0),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [1, 0], [1, 1], [0, 1]], 0),
        (2, 2, [[0, 0], [1, 1]], [[0, 0], [1, 0], [1, 1], [0, 1]], 7),
        (4, 4, [], [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2], [0, 3], [1, 3]], 9),
        (4, 4, [[0, 0], [1, 1], [2, 2], [3, 3]], [[0, 0], [1, 0], [0, 1], [1, 1], [0, 2], [1, 2], [0, 3], [1, 3]], 0),
    ]


def gen_large(rng):
    out = []
    for _ in range(3):
        n, m = 70, 70
        edges = []
        for l in range(n):
            for r in range(m):
                if rng.random() < 0.35:
                    edges.append([l, r])
        arrival_order = [[0, i] for i in range(n)] + [[1, j] for j in range(m)]
        rng.shuffle(arrival_order)
        deletion_cost = rng.choice([1, 2, 5])
        out.append((n, m, edges, arrival_order, deletion_cost))
    return out
