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
xor_cut_with_component_capacity(n, edges, labels, costs, capacity)

Given an undirected tree G with n vertices numbered 0..n-1, each vertex v has:
- labels[v] in {0, 1}, a parity bit;
- costs[v], a nonnegative integer removal cost.

Choose a set S of vertices to remove. The remaining graph G - S splits into connected components. A component is valid iff it contains at most `capacity` vertices whose label is 1.

Return the minimum total cost of a vertex set S such that every connected component of G - S is valid. Deleting every vertex is always feasible.

Rules:
- `edges` is a list of undirected edges [u, v].
- The input graph is guaranteed to be a tree.
- `capacity` is a nonnegative integer.
- Return an integer: the minimum achievable removal cost.
- Input limits: 0 <= n <= 2000, 0 <= capacity <= 3, 0 <= costs[v] <= 1000.
- A solution must handle the largest inputs in about one second.

Worked example:
xor_cut_with_component_capacity(3, [[0, 1], [1, 2]], [1, 0, 1], [5, 1, 5], 1)
returns 1
because removing vertex 1 leaves components {0} and {2}, each with exactly one label-1 vertex; the original component has two label-1 vertices and violates capacity 1.
'''

ENTRY = "xor_cut_with_component_capacity"


def brute(n, edges, labels, costs, capacity):
    if n == 0:
        return 0
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    best = None
    for mask in range(0, 1 << n):
        removed = [((mask >> i) & 1) == 1 for i in range(n)]
        seen = [False] * n
        ok = True
        for start in range(n):
            if removed[start] or seen[start]:
                continue
            stack = [start]
            seen[start] = True
            odd = 0
            while stack:
                x = stack.pop()
                if labels[x] == 1:
                    odd += 1
                for y in adj[x]:
                    if not removed[y] and not seen[y]:
                        seen[y] = True
                        stack.append(y)
            if odd > capacity:
                ok = False
                break
        if ok:
            cost = sum(costs[i] for i in range(n) if removed[i])
            if best is None or cost < best:
                best = cost
    return best


def _random_tree(rng, n):
    edges = []
    for i in range(1, n):
        parent = rng.randrange(i)
        edges.append([parent, i])
    return edges


def gen_small(rng):
    tuples = [
        (0, [], [], [], 0),
        (1, [], [0], [5], 0),
        (1, [], [1], [7], 0),
        (1, [], [1], [7], 1),
        (1, [], [1], [0], 0),
        (2, [[0, 1]], [0, 0], [3, 4], 0),
        (2, [[0, 1]], [1, 1], [3, 4], 1),
        (2, [[0, 1]], [1, 1], [3, 4], 2),
        (3, [[0, 1], [1, 2]], [1, 0, 1], [5, 1, 5], 1),
        (3, [[0, 1], [1, 2]], [1, 1, 1], [2, 2, 2], 1),
        (3, [[0, 1], [1, 2]], [1, 1, 1], [2, 2, 2], 2),
        (4, [[0, 1], [1, 2], [1, 3]], [1, 0, 1, 1], [1, 9, 1, 1], 1),
        (4, [[0, 1], [1, 2], [1, 3]], [1, 1, 1, 1], [0, 0, 0, 0], 0),
        (5, [[0, 1], [1, 2], [2, 3], [2, 4]], [0, 1, 0, 1, 1], [4, 1, 4, 1, 1], 1),
        (5, [[0, 1], [1, 2], [2, 3], [2, 4]], [1, 0, 1, 0, 1], [2, 2, 2, 2, 2], 2),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [1, 1, 1, 1, 1, 1], [1] * 6, 1),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [0] * 6, [0] * 6, 0),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [1] * 6, [100] * 6, 3),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 6)
        edges = _random_tree(rng, n)
        labels = [rng.randint(0, 1) for _ in range(n)]
        costs = [rng.randint(0, 5) for _ in range(n)]
        capacity = rng.randint(0, 2)
        tuples.append((n, edges, labels, costs, capacity))
    return tuples


def gen_large(rng):
    n = 2000

    path_edges = [[i, i + 1] for i in range(n - 1)]
    path_labels = [rng.randint(0, 1) for _ in range(n)]
    path_costs = [rng.randint(1, 1000) for _ in range(n)]

    tree_edges = _random_tree(rng, n)
    tree_labels = [rng.randint(0, 1) for _ in range(n)]
    tree_costs = [rng.randint(1, 1000) for _ in range(n)]

    star_edges = [[0, i] for i in range(1, n)]
    star_labels = [rng.randint(0, 1) for _ in range(n)]
    star_costs = [rng.randint(1, 1000) for _ in range(n)]

    return [
        (n, path_edges, path_labels, path_costs, 1),
        (n, tree_edges, tree_labels, tree_costs, 2),
        (n, star_edges, star_labels, star_costs, 1),
    ]
