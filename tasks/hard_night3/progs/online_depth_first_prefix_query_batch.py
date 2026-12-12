import random

SPEC = '''
online_depth_first_prefix_query_batch(n, edges, queries)

Build a rooted tree on vertices 0..n-1 from edges. edges has length n-1 and edge i (0-based) connects vertex i+1 to an earlier vertex parent[i+1] < i+1; the tuple may be given in either order. For p in [0, n-1], T_p is the tree formed by vertices 0..p and edges 0..p-1. T_0 is just vertex 0.

Queries are tuples:
- ("prefix_lca", p, u, v): u and v are in [0, p]. Return the LCA of u and v in T_p.
- ("heavy_path", p, v): v is in [0, p]. In T_p rooted at 0, compute subtree sizes. A heavy child of a node is the child with the largest subtree size; ties are broken by the smaller vertex label. The heavy path from v is the path obtained by repeatedly moving from a node to its heavy child, and its length is the number of edges on that path. A leaf has heavy path length 0.

Return a list of answers in the same order as queries.

Limits: n up to 200000, len(queries) up to 200000, p in [0, n-1]. A correct solution must handle the largest inputs in about one second.

Worked example:
n = 4
edges = [(0, 1), (1, 2), (2, 3)]
queries = [("prefix_lca", 3, 0, 3), ("heavy_path", 3, 0), ("heavy_path", 3, 1)]
returns [0, 3, 2]
'''

ENTRY = "online_depth_first_prefix_query_batch"


def brute(n, edges, queries):
    parent = [0] * n
    children = [[] for _ in range(n)]
    for i, edge in enumerate(edges):
        child = i + 1
        u, v = edge
        other = v if u == child else u
        parent[child] = other
        children[other].append(child)

    def build(p):
        ch = [[] for _ in range(p + 1)]
        par = [0] * (p + 1)
        for i in range(p):
            child = i + 1
            u, v = edges[i]
            other = v if u == child else u
            par[child] = other
            ch[other].append(child)
        return par, ch

    def lca(p, u, v):
        par, ch = build(p)
        depth = [0] * (p + 1)
        order = []
        stack = [0]
        while stack:
            x = stack.pop()
            order.append(x)
            for y in ch[x]:
                depth[y] = depth[x] + 1
                stack.append(y)
        def lift(x, d):
            for _ in range(d):
                x = par[x]
            return x
        if depth[u] < depth[v]:
            u, v = v, u
        u = lift(u, depth[u] - depth[v])
        while u != v:
            u = par[u]
            v = par[v]
        return u

    def heavy_path(p, v):
        par, ch = build(p)
        size = [1] * (p + 1)

        def postorder(x):
            for y in ch[x]:
                postorder(y)
                size[x] += size[y]
        postorder(0)

        def heavy_child(x):
            best = None
            best_size = -1
            for y in ch[x]:
                if size[y] > best_size or (size[y] == best_size and (best is None or y < best)):
                    best = y
                    best_size = size[y]
            return best

        def rec(x):
            c = heavy_child(x)
            if c is None:
                return 0
            return 1 + rec(c)
        return rec(v)

    answers = []
    for q in queries:
        if q[0] == "prefix_lca":
            _, p, u, v = q
            answers.append(lca(p, u, v))
        elif q[0] == "heavy_path":
            _, p, v = q
            answers.append(heavy_path(p, v))
        else:
            raise ValueError("unknown query")
    return answers


def gen_small(rng):
    cases = []
    cases.append((1, [], [("prefix_lca", 0, 0, 0), ("heavy_path", 0, 0)]))
    cases.append((2, [(0, 1)], [("prefix_lca", 1, 0, 1), ("heavy_path", 1, 0), ("heavy_path", 1, 1)]))
    cases.append((3, [(0, 1), (0, 2)], [("prefix_lca", 2, 1, 2), ("heavy_path", 2, 0), ("heavy_path", 2, 1)]))
    cases.append((4, [(0, 1), (1, 2), (2, 3)], [("prefix_lca", 3, 0, 3), ("heavy_path", 3, 0), ("heavy_path", 3, 1)]))
    cases.append((5, [(0, 1), (0, 2), (1, 3), (1, 4)], [("prefix_lca", 4, 3, 4), ("heavy_path", 4, 1), ("heavy_path", 4, 0)]))
    cases.append((6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [("prefix_lca", 5, 0, 5), ("heavy_path", 5, 0), ("heavy_path", 5, 5)]))
    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            par = rng.randint(0, i - 1)
            edges.append((par, i))
        queries = []
        for _ in range(rng.randint(1, 5)):
            p = rng.randint(0, n - 1)
            if rng.random() < 0.5:
                u = rng.randint(0, p)
                v = rng.randint(0, p)
                queries.append(("prefix_lca", p, u, v))
            else:
                v = rng.randint(0, p)
                queries.append(("heavy_path", p, v))
        cases.append((n, edges, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        edges = []
        for i in range(1, n):
            par = rng.randint(0, i - 1)
            edges.append((par, i))
        queries = []
        for _ in range(150000):
            p = rng.randint(0, n - 1)
            if rng.random() < 0.5:
                u = rng.randint(0, p)
                v = rng.randint(0, p)
                queries.append(("prefix_lca", p, u, v))
            else:
                v = rng.randint(0, p)
                queries.append(("heavy_path", p, v))
        cases.append((n, edges, queries))
    return cases
