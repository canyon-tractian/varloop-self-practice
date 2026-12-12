SPEC = r'''
offline_lca_batch_subtree_query(n, edges, anchors, queries)

Given a tree with n nodes numbered 0..n-1, undirected edges, and node 0 as the root, answer many node-pair queries.

For each query (u, v):
1. Compute l = LCA(u, v) in the rooted tree.
2. If l is one of the anchor nodes, output l.
3. Otherwise output the deepest anchor that is a strict ancestor of l. If no such anchor exists, output -1.

Return a list of integers, one per query, in the same order.

Rules:
- n >= 0; edges form a tree on n nodes; anchors are distinct node indices; queries are pairs of node indices.
- Node 0 is the root and has depth 0.
- LCA(x, x) = x.
- Input limits: n <= 200000, |edges| = n - 1, |anchors| <= 20000, |queries| <= 200000. The solution must handle the largest sizes in about a second.
- Arguments and return values are plain Python literals.

Worked example:
n = 4
edges = [(0, 1), (0, 2), (1, 3)]
anchors = [1]
queries = [(3, 1), (3, 3), (3, 2), (2, 2)]
Output: [1, 1, -1, -1]
'''

ENTRY = "offline_lca_batch_subtree_query"

def brute(n, edges, anchors, queries):
    if n == 0:
        return []
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    parent = [0] * n
    depth = [0] * n
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                depth[v] = depth[u] + 1
                stack.append(v)

    anchor_set = set(anchors)

    def lca(u, v):
        while depth[u] > depth[v]:
            u = parent[u]
        while depth[v] > depth[u]:
            v = parent[v]
        if u == v:
            return u
        while parent[u] != parent[v]:
            u = parent[u]
            v = parent[v]
        return parent[u]

    def nearest_anchor_ancestor(node):
        node = parent[node]
        while node != 0:
            if node in anchor_set:
                return node
            node = parent[node]
        return -1

    answers = []
    for u, v in queries:
        l = lca(u, v)
        if l in anchor_set:
            answers.append(l)
        else:
            answers.append(nearest_anchor_ancestor(l))
    return answers

def gen_small(rng):
    def random_tree(n):
        if n == 0:
            return []
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(1, n):
            child = perm[i]
            parent = perm[rng.randrange(i)]
            edges.append((parent, child))
        return edges

    def random_anchors(n, k):
        if n == 0:
            return []
        k = max(0, min(k, n))
        return list(rng.sample(range(n), k))

    def random_queries(n, m):
        if n == 0:
            return []
        qs = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            qs.append((u, v))
        return qs

    cases = [
        (0, [], [], []),
        (1, [], [], [(0, 0)]),
        (1, [], [0], [(0, 0)]),
        (2, [(0, 1)], [], [(0, 1), (1, 1)]),
        (2, [(0, 1)], [1], [(0, 1), (1, 1), (0, 0)]),
        (3, [(0, 1), (0, 2)], [0], [(1, 2), (1, 1), (2, 2)]),
        (3, [(0, 1), (1, 2)], [2], [(2, 2), (0, 2), (1, 2)]),
        (4, [(0, 1), (0, 2), (1, 3)], [1], [(3, 1), (3, 3), (3, 2), (2, 2)]),
        (4, [(0, 1), (0, 2), (1, 3)], [0, 1, 2, 3], [(3, 2), (3, 3), (2, 2), (0, 3)]),
        (5, [(0, 1), (1, 2), (1, 3), (3, 4)], [3], [(4, 2), (4, 4), (2, 3), (4, 3)]),
        (4, [(0, 1), (0, 2), (1, 3)], [1, 2], [(3, 2), (3, 3), (2, 2), (1, 2)]),
        (6, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)], [1, 2], [(3, 5), (4, 5), (3, 4), (5, 5)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 7)
        edges = random_tree(n)
        anchors = random_anchors(n, rng.randint(0, 2))
        queries = random_queries(n, rng.randint(0, 5))
        cases.append((n, edges, anchors, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        edges = [(i, i + 1) for i in range(n - 1)]
        anchors = list(rng.sample(range(n), 2000))
        queries = []
        for _ in range(200000):
            u = rng.randrange(n)
            v = rng.randrange(n)
            queries.append((u, v))
        cases.append((n, edges, anchors, queries))
    return cases
