import random

SPEC = '''
bottleneck_path_adjacent_forbidden_labels(n, edges, vertex_labels, forbidden, source, sink)

You are given a directed graph with n vertices numbered 0 through n-1. `edges` is a list of (u, v, cost) triples, meaning there is a directed edge from u to v with the given integer cost. `vertex_labels` is a list of length n containing the label of each vertex. `forbidden` is a list of ordered label pairs that may not appear as adjacent labels along a path. `source` and `sink` are vertex indices.

A path is a sequence of distinct vertices starting at `source` and ending at `sink`. The cost of a path is the maximum edge cost on it; a one-vertex path has cost 0. The labels of a path are the vertex labels in path order. A path is valid when no ordered pair of adjacent labels in the path is present in `forbidden`.

Return the minimum cost among all valid paths, or None if no valid path exists. If `source == sink`, return 0.

Input limits: 1 <= n <= 2000, 0 <= len(edges) <= 8000, labels are integers from 0 to 5, `forbidden` contains at most 10 ordered label pairs, and costs are integers from 0 to 10^9. The solution must handle the largest sizes in about one second.

Worked example:
n = 3
edges = [(0, 1, 10), (1, 2, 3), (0, 2, 7)]
vertex_labels = [0, 1, 0]
forbidden = []
source = 0
sink = 2

The path 0 -> 1 -> 2 has cost 10, while the path 0 -> 2 has cost 7. Return 7.
'''

ENTRY = "bottleneck_path_adjacent_forbidden_labels"


def brute(n, edges, vertex_labels, forbidden, source, sink):
    if source == sink:
        return 0
    adj = [[] for _ in range(n)]
    for u, v, cost in edges:
        adj[u].append((v, cost))
    forbidden_set = set(tuple(pair) for pair in forbidden)
    best = None
    visited = [False] * n
    path = [source]
    visited[source] = True

    def dfs(u, current_max):
        nonlocal best
        if u == sink:
            if best is None or current_max < best:
                best = current_max
            return
        for v, cost in adj[u]:
            if visited[v]:
                continue
            if (vertex_labels[u], vertex_labels[v]) in forbidden_set:
                continue
            visited[v] = True
            path.append(v)
            dfs(v, max(current_max, cost))
            path.pop()
            visited[v] = False

    dfs(source, 0)
    return best


def gen_small(rng):
    cases = [
        (1, [], [0], [], 0, 0),
        (2, [], [0, 1], [], 0, 1),
        (2, [(0, 1, 5)], [0, 1], [], 0, 1),
        (2, [(0, 1, 5)], [0, 1], [(0, 1)], 0, 1),
        (3, [(0, 1, 10), (1, 2, 3)], [0, 1, 0], [], 0, 2),
        (3, [(0, 1, 10), (1, 2, 3), (0, 2, 7)], [0, 1, 0], [], 0, 2),
        (3, [(0, 1, 10), (1, 2, 3), (0, 2, 7)], [0, 1, 0], [(0, 0)], 0, 2),
        (4, [(0, 1, 1), (1, 2, 100), (2, 3, 1), (0, 3, 50)], [0, 1, 0, 1], [], 0, 3),
        (3, [(0, 1, 5), (1, 2, 5), (0, 2, 5)], [0, 1, 0], [], 0, 2),
        (2, [(0, 1, 0)], [0, 1], [], 0, 1),
        (2, [(0, 1, 10 ** 9)], [0, 1], [], 0, 1),
        (2, [(0, 1, 5)], [0, 1], [(1, 0)], 0, 1),
        (2, [(0, 1, 5)], [0, 0], [(0, 0)], 0, 1),
        (2, [(0, 1, 5)], [0, 0], [], 0, 1),
        (3, [(0, 1, 1)], [0, 1, 2], [], 0, 2),
        (2, [(0, 1, 1), (1, 0, 1)], [0, 1], [], 0, 1),
        (1, [], [0], [(0, 0)], 0, 0),
        (3, [(0, 1, 9), (1, 2, 9), (0, 2, 4)], [0, 1, 0], [(0, 1)], 0, 2),
        (3, [(0, 1, 5), (1, 2, 5), (0, 2, 5)], [0, 1, 0], [(0, 1)], 0, 2),
        (4, [(0, 1, 5), (1, 3, 5), (0, 2, 5), (2, 3, 5)], [0, 1, 0, 1], [(0, 1)], 0, 3),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4)], [0, 1, 0, 1, 0], [(0, 0), (1, 1)], 0, 4),
        (3, [(0, 1, 1), (1, 2, 1)], [0, 0, 0], [(0, 0)], 0, 2),
        (3, [(0, 1, 1), (1, 2, 1)], [0, 0, 0], [], 0, 2),
        (2, [(0, 1, 7)], [1, 2], [(1, 2)], 0, 1),
        (2, [(0, 1, 7)], [1, 2], [(2, 1)], 0, 1),
        (3, [(0, 1, 8), (1, 2, 8), (0, 2, 2)], [0, 1, 0], [(0, 0), (1, 1)], 0, 2),
    ]
    for _ in range(5):
        n = 4
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edges.append((u, v, rng.randint(0, 20)))
        labels = [rng.randint(0, 1) for _ in range(n)]
        forbidden = [
            pair for pair in [(0, 0), (0, 1), (1, 0), (1, 1)]
            if rng.random() < 0.2
        ]
        cases.append((n, edges, labels, forbidden, 0, n - 1))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        edges = []
        for u in range(n):
            for v in range(u + 1, min(n, u + 5)):
                edges.append((u, v, rng.randint(1, 10 ** 9)))
        labels = [i % 2 for i in range(n)]
        forbidden = [(0, 0), (1, 1)]
        cases.append((n, edges, labels, forbidden, 0, n - 1))
    return cases
