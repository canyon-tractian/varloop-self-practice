SPEC = '''
tree_path_xor_label_cover_cost(n, edges, labels)

Given a tree with vertices labeled 0..n-1 and an unordered edge list `edges`, and an integer label `labels[i]` for each vertex, choose a path cover: a partition of all vertices into paths, where each path is a sequence of adjacent vertices in the tree.

The boundary cost of a path is the xor of the labels of its two endpoints. A singleton path has boundary cost equal to its label. The cost of a path cover is the sum of the boundary costs of its paths. Return the minimum possible cost as an integer.

Rules:
- `n` is the number of vertices; `edges` has `n - 1` unordered pairs; `labels` has length `n`.
- Labels are nonnegative integers up to 2**32 - 1.
- A path in a tree is a connected subgraph whose maximum degree is at most 2.
- Any optimal partition may be chosen; only the minimum cost is returned.
- Input size limits: `n` up to 200000, labels up to 2**32 - 1. The solution must handle the largest sizes in about a second.

Worked example:
`tree_path_xor_label_cover_cost(3, [(0, 1), (1, 2)], [1, 2, 3])` returns `2`.
'''

ENTRY = "tree_path_xor_label_cover_cost"


def brute(n, edges, labels):
    adj = [set() for _ in range(n)]
    for edge in edges:
        u, v = edge
        adj[u].add(v)
        adj[v].add(u)

    full = (1 << n) - 1

    def mask_vertices(mask):
        return [i for i in range(n) if (mask >> i) & 1]

    def is_path_mask(mask):
        verts = mask_vertices(mask)
        if not verts:
            return False
        start = verts[0]
        seen = {start}
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if (mask >> v) & 1 and v not in seen:
                    seen.add(v)
                    stack.append(v)
        if len(seen) != len(verts):
            return False
        for u in verts:
            deg = sum(1 for v in adj[u] if (mask >> v) & 1)
            if deg > 2:
                return False
        return True

    path_masks = [mask for mask in range(1, 1 << n) if is_path_mask(mask)]

    def path_cost(mask):
        verts = mask_vertices(mask)
        if len(verts) == 1:
            return labels[verts[0]]
        deg = [0] * n
        for u in verts:
            for v in adj[u]:
                if (mask >> v) & 1:
                    deg[u] += 1
        endpoints = [u for u in verts if deg[u] == 1]
        return labels[endpoints[0]] ^ labels[endpoints[1]]

    best = float("inf")

    def rec(used, cost):
        nonlocal best
        if used == full:
            if cost < best:
                best = cost
            return
        unused = full ^ used
        start = (unused & -unused).bit_length() - 1
        for mask in path_masks:
            if mask & used:
                continue
            if not ((mask >> start) & 1):
                continue
            rec(used | mask, cost + path_cost(mask))

    rec(0, 0)
    return best


def gen_small(rng):
    return [
        (0, [], []),
        (1, [], [5]),
        (2, [(0, 1)], [3, 4]),
        (2, [(0, 1)], [7, 7]),
        (3, [(0, 1), (1, 2)], [1, 2, 3]),
        (3, [(0, 1), (0, 2)], [1, 2, 3]),
        (4, [(0, 1), (1, 2), (1, 3)], [0, 0, 0, 0]),
        (4, [(0, 1), (1, 2), (2, 3)], [9, 9, 9, 9]),
        (4, [(0, 1), (0, 2), (0, 3)], [1, 2, 3, 4]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 2, 3, 4, 5]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [0, 0, 0, 0, 0]),
        (5, [(2, 0), (2, 1), (2, 3), (2, 4)], [5, 5, 5, 5, 5]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 2, 4, 8, 16, 32]),
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [1, 2, 3, 4, 5, 6]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [15, 15, 15, 15, 15, 15]),
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [0, 0, 0, 0, 0, 0]),
        (3, [(0, 1), (0, 2)], [0, 0, 0]),
        (4, [(0, 1), (1, 2), (1, 3)], [1, 1, 1, 1]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [2, 3, 1, 2, 3]),
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)], [2, 3, 1, 2, 3]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [0, 1, 2, 3, 4, 5]),
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [5, 4, 3, 2, 1, 0]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [255, 255, 255, 255, 255, 255]),
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [255, 255, 255, 255, 255, 255]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [2**31 - 1, 2**31 - 1, 0, 2**31 - 1, 1]),
        (6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)], [2**31 - 1, 0, 2**31 - 1, 0, 2**31 - 1, 0]),
        (4, [(0, 1), (1, 2), (1, 3)], [13, 17, 29, 31]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [8, 4, 2, 1, 8]),
    ]


def gen_large(rng):
    return [
        (200000, [(i, i + 1) for i in range(199999)], [0] * 200000),
        (100000, [(0, i) for i in range(1, 100000)], [7] * 100000),
        (50000, [(i, i + 1) for i in range(49999)], [5] * 50000),
    ]
