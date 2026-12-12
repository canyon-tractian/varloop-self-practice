import random
from collections import deque

SPEC = '''
prefix_depth_cut_vertex_min_matrix

Signature:
    prefix_depth_cut_vertex_min_matrix(n, parent, weights)

Input:
    n: number of vertices, 0 <= n <= 160.
    parent: list of length n. parent[0] == -1. For i > 0, 0 <= parent[i] < i.
             This describes a rooted tree at vertex 0.
    weights: list of length n of nonnegative integers, 0 <= weights[i] <= 10**9.

Output:
    An n x n list of integers matrix M, where M[u][v] is the minimum total weight of a
    set S of vertices such that, after deleting all vertices in S, vertices u and v are
    not in the same connected component of the remaining tree.
    If u == v, M[u][v] == 0.
    If u != v, S may include u, v, or any other vertices. If u or v is deleted, u and v
    are not in the same component.

Rules:
    - The tree is connected before deletion.
    - Vertex weights are nonnegative.
    - The answer for every ordered pair (u, v) is required.
    - The solution must handle n = 160 in about one second.

Worked example:
    n = 4
    parent = [-1, 0, 1, 2]
    weights = [5, 4, 3, 2]

    The tree is 0 - 1 - 2 - 3.
    The returned matrix is:
        [[0, 4, 3, 2],
         [4, 0, 3, 2],
         [3, 3, 0, 2],
         [2, 2, 2, 0]]
'''

ENTRY = "prefix_depth_cut_vertex_min_matrix"


def _same_component(u, v, removed, adj):
    if u in removed or v in removed:
        return False
    seen = {u}
    dq = deque([u])
    while dq:
        x = dq.popleft()
        if x == v:
            return True
        for y in adj[x]:
            if y in removed or y in seen:
                continue
            seen.add(y)
            dq.append(y)
    return False


def brute(n, parent, weights):
    adj = [[] for _ in range(n)]
    for i in range(1, n):
        p = parent[i]
        adj[p].append(i)
        adj[i].append(p)

    INF = 10 ** 18
    result = []
    for u in range(n):
        row = []
        for v in range(n):
            if u == v:
                row.append(0)
                continue
            best = INF
            for mask in range(1, 1 << n):
                removed = {i for i in range(n) if ((mask >> i) & 1)}
                if not _same_component(u, v, removed, adj):
                    value = sum(weights[i] for i in removed)
                    if value < best:
                        best = value
            row.append(best)
        result.append(row)
    return result


def _random_tree(rng, n, wmax):
    parent = [-1] * n
    for i in range(1, n):
        parent[i] = rng.randrange(i)
    weights = [rng.randint(0, wmax) for _ in range(n)]
    return parent, weights


def gen_small(rng):
    tuples = [
        (0, [], []),
        (1, [-1], [7]),
        (1, [-1], [0]),
        (2, [-1, 0], [3, 4]),
        (2, [-1, 0], [0, 0]),
        (3, [-1, 0, 0], [1, 2, 2]),
        (3, [-1, 0, 0], [2, 2, 2]),
        (3, [-1, 0, 0], [0, 0, 0]),
        (4, [-1, 0, 1, 1], [5, 1, 2, 3]),
        (4, [-1, 0, 1, 2], [100, 1, 2, 3]),
        (4, [-1, 0, 1, 2], [1, 100, 2, 3]),
        (4, [-1, 0, 1, 2], [9, 8, 7, 6]),
    ]
    for _ in range(20):
        n = rng.randint(2, 5)
        parent, weights = _random_tree(rng, n, 5)
        tuples.append((n, parent, weights))
    return tuples


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 150
        parent, weights = _random_tree(rng, n, 100)
        out.append((n, parent, weights))
    return out
