import random
import itertools
import collections

SPEC = '''
minimum_edge_deletion_for_xor_balanced_tree(n, edges, weights)

Given a tree with n vertices numbered 0 through n-1 and n-1 undirected edges listed as [u, v], each edge i has a nonnegative integer xor weight weights[i]. We may delete any subset of edges. After deletion, the graph splits into connected components. The xor-sum of a component is the xor of the weights of the edges inside that component; vertices contribute 0, and a component with no edges has xor-sum 0. We need every remaining component to have xor-sum 0.

Return the minimum number of edges to delete.

Rules:
- The input is always a valid tree: connected, acyclic, with exactly n-1 edges.
- 1 <= n <= 2000.
- 0 <= weights[i] < 2^30.
- The solution must handle the largest sizes in about one second.
- Arguments and return values are plain Python literals.

Worked example:
minimum_edge_deletion_for_xor_balanced_tree(3, [[0, 1], [1, 2]], [5, 0]) == 1
Delete edge 0. The remaining component {1, 2} has xor-sum 0, and the singleton components have xor-sum 0. Deleting 0 edges is impossible because the whole tree has xor-sum 5.
'''

ENTRY = "minimum_edge_deletion_for_xor_balanced_tree"

def brute(n, edges, weights):
    m = len(edges)
    for k in range(0, m + 1):
        for deleted_tuple in itertools.combinations(range(m), k):
            deleted = set(deleted_tuple)
            adj = [[] for _ in range(n)]
            for i, (u, v) in enumerate(edges):
                if i in deleted:
                    continue
                adj[u].append((v, i))
                adj[v].append((u, i))
            seen = [False] * n
            ok = True
            for start in range(n):
                if seen[start]:
                    continue
                seen[start] = True
                xor_sum = 0
                stack = [start]
                while stack:
                    u = stack.pop()
                    for v, i in adj[u]:
                        if not seen[v]:
                            seen[v] = True
                            xor_sum ^= weights[i]
                            stack.append(v)
                if xor_sum != 0:
                    ok = False
                    break
            if ok:
                return k
    return m

def gen_small(rng):
    cases = [
        (1, [], []),
        (2, [[0, 1]], [0]),
        (2, [[0, 1]], [1]),
        (3, [[0, 1], [1, 2]], [5, 0]),
        (3, [[0, 1], [1, 2]], [1, 1]),
        (4, [[0, 1], [1, 2], [2, 3]], [7, 7, 0]),
        (4, [[0, 1], [1, 2], [2, 3]], [3, 5, 6]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [0, 0, 0, 0, 0]),
        (7, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [2 ** 29, 2 ** 29, 0, 0, 0, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 8)
        p = list(range(n))
        rng.shuffle(p)
        edges = [[p[i], p[i + 1]] for i in range(n - 1)]
        weights = [rng.randint(0, 15) for _ in range(n - 1)]
        cases.append((n, edges, weights))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        p = list(range(n))
        rng.shuffle(p)
        edges = [[p[i], p[i + 1]] for i in range(n - 1)]
        weights = [rng.randint(0, 2 ** 30 - 1) for _ in range(n - 1)]
        cases.append((n, edges, weights))
    return cases
