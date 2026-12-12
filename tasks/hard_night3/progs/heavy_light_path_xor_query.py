import random

SPEC = '''
heavy_light_path_xor_query: Given rooted trees and labeled edges, answer batched queries asking for xor-like path aggregates restricted by heavy/light decomposition rules.

Signature:
heavy_light_path_xor_query(n, parent, edge_xor, queries)

Return value:
A list of integers, one per query, in the same order as queries.

Input rules:
- Nodes are 0..n-1. Node 0 is the root.
- parent[0] == -1. For i >= 1, parent[i] is the parent of i. The parent array describes a rooted tree at 0.
- edge_xor[i] is the xor weight of the edge between parent[i] and i. edge_xor[0] is ignored.
- subtree_size[v] is the number of nodes in the subtree rooted at v.
- The heavy child of v is the child c of v that maximizes subtree_size[c]. Ties are broken by choosing the smaller child index.
- The edge between v and c is heavy iff c is the heavy child of v; otherwise it is light.
- Each query is (u, v, mode).
- mode 0 asks for the xor of edge_xor over all edges on the unique path from u to v.
- mode 1 asks for the xor of edge_xor over only the light edges on the unique path from u to v.
- mode 2 asks for the xor of edge_xor over only the heavy edges on the unique path from u to v.
- If u == v, the path has no edges and the xor is 0.

Limits:
- 1 <= n <= 200000.
- 0 <= len(queries) <= 200000.
- 0 <= edge_xor[i] < 2**31.
- mode is 0, 1, or 2.
- The solution must handle the largest sizes in about a second.

Worked example:
n = 4
parent = [-1, 0, 0, 2]
edge_xor = [0, 5, 3, 7]
queries = [(0, 3, 0), (0, 3, 1), (0, 3, 2), (0, 1, 1), (1, 3, 0), (1, 3, 1), (1, 3, 2)]

The tree is 0 -> 1 and 0 -> 2 -> 3. Edge 0-2 is heavy, edge 2-3 is heavy, and edge 0-1 is light.
Return: [4, 0, 4, 5, 1, 5, 4]
'''

ENTRY = "heavy_light_path_xor_query"

def brute(n, parent, edge_xor, queries):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    size = [1] * n
    order = []
    stack = [0]
    while stack:
        v = stack.pop()
        order.append(v)
        stack.extend(children[v])
    for v in reversed(order):
        for c in children[v]:
            size[v] += size[c]

    heavy = [-1] * n
    for v in range(n):
        best = -1
        best_size = -1
        for c in children[v]:
            if size[c] > best_size:
                best_size = size[c]
                best = c
        heavy[v] = best

    is_heavy = [False] * n
    for i in range(1, n):
        if heavy[parent[i]] == i:
            is_heavy[i] = True

    depth = [-1] * n
    depth[0] = 0
    stack = [0]
    while stack:
        v = stack.pop()
        for c in children[v]:
            depth[c] = depth[v] + 1
            stack.append(c)

    def path_edge_ids(u, v):
        ancestors = set()
        x = u
        while x != -1:
            ancestors.add(x)
            x = parent[x]

        edges = []
        x = v
        while x not in ancestors:
            edges.append(x)
            x = parent[x]
        lca = x

        y = u
        while y != lca:
            edges.append(y)
            y = parent[y]
        return edges

    results = []
    for u, v, mode in queries:
        edges = path_edge_ids(u, v)
        xor_all = 0
        xor_heavy = 0
        for i in edges:
            xor_all ^= edge_xor[i]
            if is_heavy[i]:
                xor_heavy ^= edge_xor[i]
        xor_light = xor_all ^ xor_heavy
        if mode == 0:
            results.append(xor_all)
        elif mode == 1:
            results.append(xor_light)
        elif mode == 2:
            results.append(xor_heavy)
        else:
            raise ValueError("bad mode")
    return results

def gen_small(rng):
    cases = []

    def add(n, parent, edge_xor, queries):
        cases.append((n, parent, edge_xor, queries))

    add(1, [-1], [0], [])
    add(2, [-1, 0], [0, 5], [(0, 1, 0), (0, 1, 1), (0, 1, 2)])
    add(3, [-1, 0, 1], [0, 1, 2], [(0, 2, 0), (0, 2, 1), (0, 2, 2), (2, 0, 0)])
    add(3, [-1, 0, 0], [0, 9, 9], [(0, 1, 0), (0, 1, 1), (0, 1, 2), (0, 2, 0), (0, 2, 1), (0, 2, 2)])
    add(4, [-1, 0, 0, 2], [0, 5, 3, 7], [(0, 3, 0), (0, 3, 1), (0, 3, 2), (0, 1, 1), (1, 3, 0), (1, 3, 1), (1, 3, 2)])
    add(4, [-1, 0, 1, 1], [0, 4, 8, 16], [(0, 3, 0), (0, 3, 1), (0, 3, 2), (2, 3, 0)])
    add(5, [-1, 0, 0, 0, 0], [0, 1, 2, 3, 4], [(0, 4, 0), (0, 4, 1), (0, 4, 2), (1, 4, 0)])
    add(5, [-1, 0, 1, 2, 3], [0, 0, 2 ** 31 - 1, 0, 2 ** 31 - 1], [(0, 4, 0), (0, 4, 1), (0, 4, 2)])
    add(6, [-1, 0, 0, 1, 1, 2], [0, 7, 8, 9, 10, 11], [(0, 5, 0), (0, 5, 1), (0, 5, 2), (3, 4, 0), (3, 4, 1), (3, 4, 2)])
    add(6, [-1, 0, 1, 2, 3, 4], [0, 1, 2, 3, 4, 5], [(0, 5, 0), (5, 0, 0), (2, 4, 0), (2, 4, 1), (2, 4, 2)])
    add(7, [-1, 0, 0, 0, 0, 0, 0], [0] + [2 ** 31 - 1] * 6, [(0, 6, 0), (0, 6, 1), (0, 6, 2)])
    add(8, [-1, 0, 1, 2, 3, 4, 5, 6], [0] + [i * i for i in range(1, 8)], [(0, 7, 0), (0, 7, 1), (0, 7, 2), (3, 5, 0)])
    add(5, [-1, 0, 0, 0, 0], [0, 0, 0, 0, 0], [(0, 0, 0), (0, 0, 1), (0, 0, 2)])
    add(4, [-1, 0, 1, 2], [0, 1, 2, 3], [(0, 3, 0), (0, 3, 1), (0, 3, 2), (1, 2, 0), (1, 2, 1), (1, 2, 2)])

    for _ in range(18):
        n = rng.randint(1, 7)
        parent = [-1] * n
        edge_xor = [0] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
            edge_xor[i] = rng.randint(0, 63)
        q = rng.randint(0, 8)
        queries = [(rng.randint(0, n - 1), rng.randint(0, n - 1), rng.randint(0, 2)) for _ in range(q)]
        cases.append((n, parent, edge_xor, queries))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        parent = [-1] * n
        edge_xor = [0] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
            edge_xor[i] = rng.randint(0, 2 ** 31 - 1)
        queries = [(rng.randint(0, n - 1), rng.randint(0, n - 1), rng.randint(0, 2)) for _ in range(q)]
        cases.append((n, parent, edge_xor, queries))
    return cases
