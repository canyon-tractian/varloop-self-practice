import random
import itertools

SPEC = '''
minimum_xor_boundary_separating_tree_regions(n, edges, labels, k)

Given a tree on vertices 0..n-1, choose exactly k vertices to be in class 1; the remaining vertices are class 0.
A vertex is on the boundary if at least one incident edge joins vertices in different classes.
The objective is the XOR of labels[v] over all boundary vertices v.
Return the minimum possible objective as an integer.

Rules:
- edges is a list of [u, v] pairs and forms a tree.
- labels has length n and each label is an integer in 0..15.
- 0 <= k <= n.
- The tree may be empty (n = 0), a single vertex, a path, a star, or any other tree.
- Input size limits: n up to 2000, labels 0..15, and the solution must handle the largest sizes in about a second.

Worked example:
minimum_xor_boundary_separating_tree_regions(3, [[0, 1], [1, 2]], [1, 2, 3], 1) == 0
Reason: choosing vertex 1 as the only class-1 vertex makes all three vertices boundary, and 1 XOR 2 XOR 3 == 0.
'''

ENTRY = "minimum_xor_boundary_separating_tree_regions"

def brute(n, edges, labels, k):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    best = None
    for chosen in itertools.combinations(range(n), k):
        in_one = [False] * n
        for i in chosen:
            in_one[i] = True

        obj = 0
        for v in range(n):
            boundary = False
            for u in adj[v]:
                if in_one[u] != in_one[v]:
                    boundary = True
                    break
            if boundary:
                obj ^= labels[v]

        if best is None or obj < best:
            best = obj

    if best is None:
        return 0
    return best

def gen_small(rng):
    tuples = [
        (0, [], [], 0),
        (1, [], [5], 0),
        (1, [], [5], 1),
        (2, [[0, 1]], [3, 5], 0),
        (2, [[0, 1]], [3, 5], 1),
        (2, [[0, 1]], [3, 5], 2),
        (3, [[0, 1], [1, 2]], [1, 1, 1], 1),
        (3, [[0, 1], [1, 2]], [1, 1, 1], 2),
        (4, [[0, 1], [1, 2], [1, 3]], [0, 1, 0, 1], 2),
        (4, [[0, 1], [1, 2], [1, 3]], [7, 7, 7, 7], 1),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [2, 3, 1, 2, 3], 2),
        (5, [[0, 1], [0, 2], [0, 3], [0, 4]], [1, 2, 3, 4, 5], 3),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [0, 0, 0, 0, 0, 0], 3),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [15, 15, 15, 15, 15, 15], 6),
        (7, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [1, 2, 3, 4, 5, 6, 7], 3),
    ]

    for _ in range(15):
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i])
        labels = [rng.randint(0, 3) for _ in range(n)]
        k = rng.randint(0, n)
        tuples.append((n, edges, labels, k))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i])
        labels = [rng.randint(0, 15) for _ in range(n)]
        k = 1000
        tuples.append((n, edges, labels, k))
    return tuples
