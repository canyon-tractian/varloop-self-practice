import random

SPEC = '''
minimum_bottleneck_edge_label_assignment(n, parent, weights)

You are given a rooted tree with nodes 0..n-1 and root 0. parent[0] is -1 and 0 <= parent[i] < i for i >= 1. weights[i] is the weight of edge (parent[i], i); weights[0] is 0.

A root-leaf path is a path from node 0 to a node that has no children.

Assign every edge a label in {0, 1}. Every root-leaf path must contain at least one edge with label 1. The label of a root-leaf path is the maximum weights[i] over the edges on that path whose label is 1.

Return the minimum possible value of the maximum path label over all root-leaf paths. If n <= 1, return 0.

Input size limits: 0 <= n <= 100000, weights are positive integers up to 10^9, and the solution must handle the largest sizes in about a second.

Worked example:
minimum_bottleneck_edge_label_assignment(4, [-1, 0, 1, 1], [0, 5, 3, 7]) == 5
'''

ENTRY = "minimum_bottleneck_edge_label_assignment"


def brute(n, parent, weights):
    if n <= 1:
        return 0

    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    leaves = [i for i in range(n) if not children[i]]

    best = None
    for mask in range(1, 1 << (n - 1)):
        labels = [0] * n
        for i in range(1, n):
            labels[i] = (mask >> (i - 1)) & 1

        ok = True
        max_path_label = 0
        for leaf in leaves:
            path = []
            v = leaf
            while v != 0:
                path.append(v)
                v = parent[v]

            chosen = [weights[v] for v in path if labels[v]]
            if not chosen:
                ok = False
                break
            max_path_label = max(max_path_label, max(chosen))

        if ok and (best is None or max_path_label < best):
            best = max_path_label

    return best


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [-1], [0]),
        (2, [-1, 0], [0, 1]),
        (2, [-1, 0], [0, 10 ** 9]),
        (3, [-1, 0, 1], [0, 4, 2]),
        (4, [-1, 0, 1, 1], [0, 5, 3, 7]),
        (4, [-1, 0, 0, 0], [0, 2, 2, 2]),
        (5, [-1, 0, 1, 2, 3], [0, 1, 2, 3, 4]),
        (5, [-1, 0, 1, 1, 2], [0, 9, 1, 1, 8]),
        (6, [-1, 0, 1, 2, 3, 4], [0, 1, 1, 1, 1, 1]),
        (6, [-1, 0, 1, 1, 2, 2], [0, 7, 7, 7, 1, 1]),
        (7, [-1, 0, 0, 0, 0, 0, 0], [0, 5, 5, 5, 5, 5, 5]),
        (7, [-1, 0, 1, 2, 3, 4, 5], [0, 1, 10 ** 9, 2, 3, 4, 5]),
    ]

    while len(cases) < 25:
        n = rng.randint(2, 9)
        parent = [-1] * n
        weights = [0] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
            weights[i] = rng.choice([1, 2, 3, 5, 10 ** 9])
        cases.append((n, parent, weights))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        parent = [-1] * n
        weights = [0] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
            weights[i] = rng.randint(1, 10 ** 9)
        cases.append((n, parent, weights))
    return cases
