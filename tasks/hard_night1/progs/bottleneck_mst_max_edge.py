SPEC = '''
bottleneck_mst_max_edge(n, edges)

You are given an undirected weighted graph with vertices numbered 0 through n - 1.
edges is a list of (u, v, w) tuples, where u and v are vertex indices, u != v, and w is a nonnegative integer weight.
The same unordered pair may not appear more than once in edges. There are no self-loops.
The graph may be disconnected.

Return the minimum possible value of the maximum edge weight over all spanning trees of the graph.
That is, choose a spanning tree whose largest edge weight is as small as possible, and return that largest weight.
If n == 1, return 0.
If the graph has no spanning tree, return -1.

Input limits: 1 <= n <= 2000, 0 <= len(edges) <= 6000, and 0 <= w <= 10**9.
The solution must handle the largest sizes in about a second.

Worked example:
bottleneck_mst_max_edge(4, [(0, 1, 5), (1, 2, 3), (2, 3, 4), (0, 3, 6)]) returns 5.
'''

ENTRY = "bottleneck_mst_max_edge"


def brute(n, edges):
    if n == 1:
        return 0

    def find(parent, x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(parent, a, b):
        ra = find(parent, a)
        rb = find(parent, b)
        if ra != rb:
            parent[rb] = ra

    best = None

    def dfs(idx, parent, chosen):
        nonlocal best
        if len(chosen) == n - 1:
            w = max(e[2] for e in chosen)
            if best is None or w < best:
                best = w
            return
        if idx == len(edges):
            return
        dfs(idx + 1, parent, chosen)
        u, v, w = edges[idx]
        if find(parent, u) != find(parent, v):
            new_parent = parent.copy()
            union(new_parent, u, v)
            dfs(idx + 1, new_parent, chosen + [(u, v, w)])

    dfs(0, list(range(n)), [])
    return -1 if best is None else best


def gen_small(rng):
    fixed = [
        (1, []),
        (2, [(0, 1, 0)]),
        (2, [(0, 1, 10 ** 9)]),
        (2, []),
        (3, [(0, 1, 4), (1, 2, 2)]),
        (3, [(0, 1, 5), (0, 2, 3), (1, 2, 4)]),
        (3, [(0, 1, 7), (0, 2, 7), (1, 2, 7)]),
        (4, [(0, 1, 9), (1, 2, 9), (2, 3, 9), (0, 3, 9)]),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 10)]),
        (4, [(0, 1, 5), (1, 2, 3), (2, 3, 4), (0, 3, 6)]),
        (4, [(0, 1, 2), (0, 2, 2), (1, 2, 2), (2, 3, 8)]),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4)]),
        (5, [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (0, 4, 5)]),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (0, 4, 100)]),
        (5, [(0, 1, 1), (0, 2, 2), (1, 2, 3), (2, 3, 4), (3, 4, 5)]),
        (5, [(0, 1, 8), (0, 2, 8), (0, 3, 8), (0, 4, 8), (1, 2, 8), (1, 3, 8), (1, 4, 8), (2, 3, 8), (2, 4, 8), (3, 4, 8)]),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4), (0, 4, 5)]),
        (5, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 4, 4), (0, 3, 100)]),
        (4, [(0, 1, 3), (0, 2, 3), (1, 2, 3), (2, 3, 3)]),
        (4, [(0, 1, 1), (0, 2, 1), (0, 3, 1)]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 2, 1)]),
        (3, [(0, 1, 0), (0, 2, 0), (1, 2, 0)]),
    ]
    out = list(fixed)
    for _ in range(12):
        n = rng.randint(1, 5)
        possible = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = rng.randint(0, min(len(possible), 6))
        chosen = rng.sample(possible, m)
        edges = [(u, v, rng.randint(0, 20)) for u, v in chosen]
        out.append((n, edges))
    return out


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2000
        m = 6000
        edges = []
        pair_set = set()
        for i in range(1, n):
            j = rng.randrange(i)
            key = (j, i)
            pair_set.add(key)
            edges.append((j, i, rng.randint(1, 10 ** 6)))
        while len(edges) < m:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            if u > v:
                u, v = v, u
            key = (u, v)
            if key in pair_set:
                continue
            pair_set.add(key)
            edges.append((u, v, rng.randint(1, 10 ** 9)))
        out.append((n, edges))
    return out
