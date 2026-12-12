import itertools
import random

SPEC = '''
minimum_weight_closed_walk_through_required_nodes(n, weights, required)

You are given a directed weighted complete graph on nodes 0, 1, ..., n-1.
weights[i][j] is the nonnegative integer cost of the directed edge i -> j.
required is a list of distinct node indices that must be visited at least once.

A closed walk is a sequence v0, v1, ..., vm = v0 such that every consecutive
pair (v_{t-1}, v_t) is a directed edge. It may repeat nodes and may have length 0.
Its weight is the sum of the weights of its edges. The walk visits node v if v
appears among v0, ..., vm.

Return the minimum weight of a closed walk that visits every node in required
at least once. If required is empty, return 0. If required has exactly one node,
the minimum weight is 0.

Input size limits:
- 0 <= n <= 40
- 0 <= len(required) <= 14
- required contains distinct integers in [0, n)
- 0 <= weights[i][j] <= 100
- The largest cases have n = 40 and len(required) = 14; a correct solution must
  finish all three such cases in about a second.

Worked example:
minimum_weight_closed_walk_through_required_nodes(
    3,
    [[0, 2, 10], [5, 0, 1], [3, 4, 0]],
    [0, 1]
)
returns 6, using the closed walk 2 -> 0 -> 1 -> 2 with weight 3 + 2 + 1 = 6.
'''

ENTRY = "minimum_weight_closed_walk_through_required_nodes"


def brute(n, weights, required):
    req = list(required)
    if not req:
        return 0
    best = None
    for s in range(n):
        remaining = [r for r in req if r != s]
        if not remaining:
            candidate = 0
            if best is None or candidate < best:
                best = candidate
            continue
        for perm in itertools.permutations(remaining):
            cost = 0
            prev = s
            for node in perm:
                cost += weights[prev][node]
                prev = node
            cost += weights[prev][s]
            if best is None or cost < best:
                best = cost
    return best


def gen_small(rng):
    return [
        (0, [], []),
        (1, [[3]], []),
        (1, [[9]], [0]),
        (2, [[0, 4], [2, 0]], []),
        (2, [[0, 4], [2, 0]], [0]),
        (2, [[0, 4], [2, 0]], [1]),
        (2, [[0, 4], [2, 0]], [0, 1]),
        (2, [[1, 1], [1, 1]], [0, 1]),
        (3, [[0, 1, 2], [3, 0, 4], [5, 6, 0]], []),
        (3, [[0, 1, 2], [3, 0, 4], [5, 6, 0]], [0]),
        (3, [[0, 1, 2], [3, 0, 4], [5, 6, 0]], [2]),
        (3, [[0, 1, 2], [3, 0, 4], [5, 6, 0]], [0, 1]),
        (3, [[0, 1, 2], [3, 0, 4], [5, 6, 0]], [0, 2]),
        (3, [[0, 1, 2], [3, 0, 4], [5, 6, 0]], [1, 2]),
        (3, [[0, 1, 2], [3, 0, 4], [5, 6, 0]], [0, 1, 2]),
        (3, [[0, 0, 0], [0, 0, 0], [0, 0, 0]], [0, 1, 2]),
        (3, [[0, 5, 5], [5, 0, 5], [5, 5, 0]], [0, 1, 2]),
        (4, [[0, 1, 9, 9], [9, 0, 1, 9], [9, 9, 0, 1], [1, 9, 9, 0]], []),
        (4, [[0, 1, 9, 9], [9, 0, 1, 9], [9, 9, 0, 1], [1, 9, 9, 0]], [0, 1, 2, 3]),
        (4, [[0, 2, 2, 2], [2, 0, 2, 2], [2, 2, 0, 2], [2, 2, 2, 0]], [0, 2]),
        (4, [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]], [0, 3]),
        (3, [[0, 10, 1], [1, 0, 10], [10, 1, 0]], [0, 1, 2]),
        (3, [[0, 0, 7], [7, 0, 0], [0, 7, 0]], [0, 1, 2]),
        (2, [[0, 0], [0, 0]], [0, 1]),
        (2, [[5, 0], [0, 5]], [0, 1]),
        (3, [[0, 1, 1], [1, 0, 1], [1, 1, 0]], [0, 1]),
        (3, [[0, 2, 3], [4, 0, 5], [6, 7, 0]], [0, 2]),
        (3, [[0, 1, 1], [1, 0, 1], [1, 1, 0]], [0, 2]),
        (4, [[0, 1, 2, 3], [4, 0, 1, 2], [3, 4, 0, 1], [2, 3, 4, 0]], [0, 1, 2]),
        (4, [[0, 1, 2, 3], [4, 0, 1, 2], [3, 4, 0, 1], [2, 3, 4, 0]], [1, 3]),
    ]


def gen_large(rng):
    cases = []
    for idx in range(3):
        n = 40
        k = 14
        if idx == 0:
            weights = [[0 for _ in range(n)] for _ in range(n)]
        else:
            weights = [[rng.randint(0, 25) for _ in range(n)] for _ in range(n)]
        required = rng.sample(list(range(n)), k)
        cases.append((n, weights, required))
    return cases
