```python
import random

SPEC = '''
minimum_label_cover_for_xor_paths_in_tree(n, edges, queries)

You are given a tree with n nodes numbered 0..n-1 and edges as a list of [u, v] pairs.
Each node may be labeled 0 or 1. For a query [u, v, t], the xor of the labels of all
nodes on the path from u to v (including both endpoints) must equal t.

Return the minimum number of distinct labels (0 and/or 1) that must be used by some
valid labeling of all n nodes. If no labeling satisfies all queries, return -1.

Input size limits: n <= 300, edges has n-1 entries, queries has at most 300 entries,
t is 0 or 1. The solution must handle the largest sizes in about one second.

Worked example:
minimum_label_cover_for_xor_paths_in_tree(2, [[0, 1]], [[0, 1, 1]])
returns 2, because the path contains nodes 0 and 1; a constant labeling gives xor 0,
while labels [1, 0] give xor 1.
'''

ENTRY = "minimum_label_cover_for_xor_paths_in_tree"


def brute(n, edges, queries):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    def path_nodes(u, v):
        parent = [-1] * n
        parent[u] = u
        stack = [u]
        while stack:
            x = stack.pop()
            if x == v:
                break
            for y in adj[x]:
                if parent[y] == -1:
                    parent[y] = x
                    stack.append(y)
        nodes = []
        x = v
        while x != u:
            nodes.append(x)
            x = parent[x]
        nodes.append(u)
        nodes.reverse()
        return nodes

    best = None
    for mask in range(1 << n):
        labels = [(mask >> i) & 1 for i in range(n)]
        ok = True
        for u, v, t in queries:
            x = 0
            for i in path_nodes(u, v):
                x ^= labels[i]
            if x != t:
                ok = False
                break
        if not ok:
            continue
        used = len(set(labels))
        if best is None or used < best:
            best = used
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        (1, [], []),
        (1, [], [[0, 0, 0]]),
        (1, [], [[0, 0, 1]]),
        (2, [[0, 1]], []),
        (2, [[0, 1]], [[0, 1, 0]]),
        (2, [[0, 1]], [[0, 1, 1]]),
        (3, [[0, 1], [1, 2]], [[0, 2, 0]]),
        (3, [[0, 1], [1, 2]], [[0, 2, 1]]),
        (3, [[0, 1], [1, 2]], [[0, 1, 0], [1, 2, 0], [0, 2, 0]]),
        (3, [[0, 1], [1, 2]], [[0, 1, 1], [1, 2, 1], [0, 2, 1]]),
        (4, [[0, 1], [1, 2], [1, 3]], [[0, 2, 0], [2, 3, 0]]),
        (4, [[0, 1], [1, 2], [1, 3]], [[0, 2, 1], [0, 3, 1]]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append([p, i])
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            t = rng.randint(0, 1)
            queries.append([u, v, t])
        tuples.append((n, edges, queries))
    return tuples


def gen_large(rng):
    tuples =