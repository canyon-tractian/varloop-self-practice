import random

SPEC = '''
tree_reroot_xor_parity_count(n, edges, node_bits, target)

You are given a tree with n nodes numbered 0..n-1. `edges` is a list of n-1 undirected edges as (a, b). `node_bits` is a list of n integers, each in 0..255. `target` is an integer in 0..255.

For nodes i and j, define path_xor(i, j) as the XOR of node_bits[k] over every node k on the unique path from i to j, inclusive of i and j. For i == j, path_xor(i, i) == node_bits[i].

Return the number of unordered pairs {i, j} with 0 <= i <= j < n such that path_xor(i, j) == target.

Rules:
- n may be 0; return 0.
- `edges` always forms a tree.
- node_bits and target are 8-bit values.
- Arguments and return values are plain Python literals.
- The largest inputs have n = 1500. A correct solution must handle all three largest cases in about one second.

Worked example:
n = 3, edges = [(0, 1), (1, 2)], node_bits = [1, 2, 3], target = 0.
Pair (0, 2) has path_xor = 1 ^ 2 ^ 3 = 0. No other unordered pair matches.
Return 1.
'''

ENTRY = "tree_reroot_xor_parity_count"


def brute(n, edges, node_bits, target):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)

    def path_xor(s, t):
        if s == t:
            return node_bits[s]
        parent = [-1] * n
        parent[s] = s
        stack = [s]
        while stack:
            u = stack.pop()
            if u == t:
                break
            for v in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    stack.append(v)
        path = []
        u = t
        while u != s:
            path.append(u)
            u = parent[u]
        path.append(s)
        x = 0
        for i in path:
            x ^= node_bits[i]
        return x

    count = 0
    for i in range(n):
        for j in range(i, n):
            if path_xor(i, j) == target:
                count += 1
    return count


def gen_small(rng):
    cases = [
        (0, [], [], 0),
        (1, [], [0], 0),
        (1, [], [0], 1),
        (1, [], [255], 255),
        (2, [(0, 1)], [7, 7], 0),
        (2, [(0, 1)], [7, 7], 1),
        (3, [(0, 1), (1, 2)], [1, 2, 3], 0),
        (3, [(0, 1), (1, 2)], [1, 2, 3], 1),
        (4, [(0, 1), (0, 2), (0, 3)], [1, 2, 3, 4], 0),
        (4, [(0, 1), (0, 2), (0, 3)], [1, 2, 3, 4], 1),
        (5, [(0, 1), (1, 2), (2, 3), (2, 4)], [5, 5, 5, 5, 5], 5),
        (5, [(0, 1), (1, 2), (2, 3), (2, 4)], [5, 5, 5, 5, 5], 0),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 2, 4, 8, 16, 32], 63),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 2, 4, 8, 16, 32], 0),
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)], [9, 9, 9, 9, 9], 0),
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)], [9, 9, 9, 9, 9], 9),
        (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], [3, 3, 3, 3, 3, 3, 3], 3),
        (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], [3, 3, 3, 3, 3, 3, 3], 0),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        node_bits = [rng.randint(0, 7) for _ in range(n)]
        target = rng.randint(0, 7)
        cases.append((n, edges, node_bits, target))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        node_bits = [rng.randint(0, 255) for _ in range(n)]
        target = rng.randint(0, 255)
        cases.append((n, edges, node_bits, target))
    return cases
