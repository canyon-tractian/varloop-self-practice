import itertools
import random

SPEC = '''
minimum_linear_width_under_layer_capacities(n, edges, weights, capacity, max_path_length)

You are given a directed acyclic graph G with n nodes numbered 0 through n-1. edges is a list of [u, v] meaning u -> v. weights is a list of n integers. capacity is an integer at least 1. max_path_length is an integer at least 0.

A topological ordering is a permutation of the nodes such that every edge goes from an earlier node to a later node. A level is a nonempty consecutive block of nodes in such an ordering. A partition of the ordering into levels is a segmentation of the n positions into blocks. A block is feasible if and only if:
1. it contains at most capacity nodes;
2. the longest directed path inside the block has at most max_path_length edges. A single node has path length 0.

The cost of a block is the maximum weight of its nodes. The cost of an ordering is the sum of the costs of the blocks in a feasible partition. The cost of the instance is the minimum cost over all topological orderings and all feasible partitions.

Return that minimum integer.

Input limits: 0 <= n <= 12, 0 <= len(edges) <= 30, 1 <= weights[i] <= 100, 1 <= capacity <= 3, 0 <= max_path_length <= 2. The graph is always acyclic. The solution must handle the largest allowed sizes in about one second.

Worked example: minimum_linear_width_under_layer_capacities(3, [[0, 1], [1, 2]], [5, 1, 9], 2, 1) returns 14. The ordering 0, 1, 2 is forced. The feasible partition [0, 1] and [2] has block costs 5 and 9, for a total of 14.
'''

ENTRY = "minimum_linear_width_under_layer_capacities"


def brute(n, edges, weights, capacity, max_path_length):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)

    best = None

    def block_cost(perm, i, j):
        nodes = perm[i:j]
        if len(nodes) > capacity:
            return None
        local = {v: k for k, v in enumerate(nodes)}
        dp = [0] * len(nodes)
        for k in range(len(nodes) - 1, -1, -1):
            v = nodes[k]
            best_dp = 0
            for w in adj[v]:
                if w in local:
                    best_dp = max(best_dp, dp[local[w]] + 1)
            dp[k] = best_dp
        if max(dp) > max_path_length:
            return None
        return max(weights[v] for v in nodes)

    def rec(perm, start, total):
        nonlocal best
        if start == n:
            if best is None or total < best:
                best = total
            return
        for end in range(start + 1, min(n, start + capacity) + 1):
            bc = block_cost(perm, start, end)
            if bc is not None:
                rec(perm, end, total + bc)

    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for i, v in enumerate(perm):
            pos[v] = i
        if any(pos[u] >= pos[v] for u, v in edges):
            continue
        rec(perm, 0, 0)

    return best


def gen_small(rng):
    cases = [
        (0, [], [], 1, 0),
        (1, [], [7], 1, 0),
        (1, [], [7], 3, 2),
        (2, [[0, 1]], [3, 4], 1, 0),
        (2, [[0, 1]], [3, 4], 2, 1),
        (2, [[0, 1]], [3, 4], 2, 0),
        (3, [[0, 1], [1, 2]], [5, 1, 9], 2, 1),
        (3, [[0, 1], [1, 2]], [5, 1, 9], 1, 0),
        (3, [[0, 1], [0, 2], [1, 2]], [1, 2, 3], 2, 1),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [9, 1, 8, 7], 2, 1),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [9, 1, 8, 7], 3, 2),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [9, 1, 8, 7], 2, 0),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [2, 2, 2, 2, 2], 2, 1),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [100, 1, 100, 1, 100], 2, 1),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [1, 100, 1, 100, 1], 3, 2),
        (6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [3, 5]], [5, 4, 3, 2, 1, 6], 2, 1),
        (6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [3, 5]], [6, 5, 4, 3, 2, 1], 3, 2),
        (6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [3, 5]], [1, 1, 1, 1, 1, 1], 2, 0),
        (3, [], [50, 50, 50], 2, 0),
        (3, [], [1, 100, 50], 3, 2),
        (4, [[0, 1], [2, 3]], [10, 20, 30, 40], 2, 1),
        (4, [[0, 1], [2, 3]], [10, 20, 30, 40], 1, 0),
        (4, [[0, 1], [2, 3]], [10, 20, 30, 40], 2, 0),
    ]

    while len(cases) < 25:
        n = rng.randint(1, 5)
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append([perm[i], perm[j]])
        weights = [rng.randint(1, 100) for _ in range(n)]
        capacity = rng.randint(1, 2)
        p = rng.randint(0, 1)
        cases.append((n, edges, weights, capacity, p))

    return cases


def gen_large(rng):
    cases = []
    for capacity, p in ((2, 1), (3, 2), (1, 0)):
        n = 12
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.3:
                    edges.append([perm[i], perm[j]])
        weights = [rng.randint(1, 100) for _ in range(n)]
        cases.append((n, edges, weights, capacity, p))
    return cases
