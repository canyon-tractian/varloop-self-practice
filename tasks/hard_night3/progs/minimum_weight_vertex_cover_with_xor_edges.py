import random

SPEC = '''
minimum_weight_vertex_cover_with_xor_edges(n, edges, vertex_weights, edge_labels, forbidden_labels)

You are given a tree with n vertices numbered 0..n-1. The list edges contains n-1 undirected edges as [u, v], and the graph is guaranteed to be a tree. vertex_weights has length n and gives the nonnegative integer weight of each vertex. edge_labels has length len(edges); each edge label is 0 or 1. forbidden_labels is a list of edge labels that must be left uncovered.

A vertex cover is a set S of vertices such that every edge whose label is not in forbidden_labels has at least one endpoint in S. Every edge whose label is in forbidden_labels must be left uncovered, meaning neither endpoint may be in S. The cost of a cover is the sum of vertex_weights over S.

Return the minimum possible cost as an int. Return -1 if no set S satisfies the constraints.

Input size limits: n is at most 120000, edges has n-1 entries, vertex_weights are integers from 0 to 1000000000, edge_labels are 0 or 1, and forbidden_labels is a subset of [0, 1]. A correct solution must handle the largest inputs in about one second.

Worked example:
minimum_weight_vertex_cover_with_xor_edges(3, [[0, 1], [1, 2]], [10, 20, 30], [0, 1], [0])
returns 30.
Reason: edge 0 has label 0 and is forbidden, so vertices 0 and 1 cannot be selected. Edge 1 has label 1 and is allowed; since vertex 1 is unavailable, vertex 2 must be selected, costing 30.
'''

ENTRY = "minimum_weight_vertex_cover_with_xor_edges"

def brute(n, edges, vertex_weights, edge_labels, forbidden_labels):
    if n == 0:
        return 0
    forbidden = set(forbidden_labels)
    best = None
    for mask in range(1, 1 << n):
        ok = True
        for (u, v), lab in zip(edges, edge_labels):
            su = (mask >> u) & 1
            sv = (mask >> v) & 1
            if lab in forbidden:
                if su or sv:
                    ok = False
                    break
            else:
                if not (su or sv):
                    ok = False
                    break
        if ok:
            cost = 0
            for i in range(n):
                if (mask >> i) & 1:
                    cost += vertex_weights[i]
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best

def gen_small(rng):
    return [
        (0, [], [], [], []),
        (1, [], [7], [], []),
        (2, [[0, 1]], [5, 9], [0], []),
        (2, [[0, 1]], [5, 9], [0], [0]),
        (2, [[0, 1]], [5, 9], [1], [1]),
        (2, [[0, 1]], [5, 9], [1], []),
        (3, [[0, 1], [1, 2]], [10, 20, 30], [0, 1], [0]),
        (3, [[0, 1], [1, 2]], [10, 20, 30], [0, 1], []),
        (3, [[0, 1], [1, 2]], [10, 20, 30], [1, 1], [1]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 1, 1, 1], [0, 1, 0], [0]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 100, 1, 100], [0, 1, 0], [0]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 100, 1, 100], [0, 1, 1], [0]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 100, 1, 100], [1, 0, 1], [0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4, 5], [0, 1, 0, 1], [0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4, 5], [0, 1, 1, 0], [0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4, 5], [1, 1, 1, 1], []),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [5, 5, 5, 5, 5], [0, 1, 0, 1], [0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [5, 5, 5, 5, 5], [0, 1, 1, 0], [0]),
        (3, [[0, 1], [0, 2]], [4, 1, 2], [0, 1], [0]),
        (3, [[0, 1], [0, 2]], [4, 1, 2], [0, 1], []),
        (4, [[0, 1], [0, 2], [0, 3]], [10, 1, 2, 3], [0, 1, 0], [0]),
        (4, [[0, 1], [0, 2], [0, 3]], [10, 1, 2, 3], [0, 1, 0], [1]),
        (2, [[0, 1]], [0, 0], [0], []),
        (3, [[0, 1], [1, 2]], [0, 0, 0], [0, 1], [0]),
        (3, [[0, 1], [1, 2]], [0, 100, 0], [0, 1], [0]),
        (4, [[0, 1], [1, 2], [2, 3]], [0, 0, 0, 0], [0, 1, 0], [0]),
        (4, [[0, 1], [1, 2], [2, 3]], [0, 0, 0, 0], [0, 1, 1], [0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [0, 0, 0, 0, 0], [0, 1, 0, 1], [0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [0, 0, 0, 0, 0], [0, 1, 1, 0], [0]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [1, 2, 3, 4, 5, 6], [0, 1, 0, 1, 0], [0]),
    ]

def gen_large(rng):
    n = 120000
    edges = []
    for i in range(1, n):
        parent = rng.randrange(i)
        edges.append([parent, i])
    vertex_weights = [rng.randint(1, 1000) for _ in range(n)]
    labels_all_one = [1 for _ in range(n - 1)]
    labels_random = [rng.randint(0, 1) for _ in range(n - 1)]
    labels_all_zero = [0 for _ in range(n - 1)]
    return [
        (n, edges, vertex_weights, labels_all_one, [0]),
        (n, edges, vertex_weights, labels_random, []),
        (n, edges, vertex_weights, labels_all_zero, [0]),
    ]
