SPEC = '''
Given an undirected tree with n vertices labeled 0, 1, ..., n-1 and n-1 undirected edges.
Function signature:

    tree_reroot_minimum_root_distance(n, edges)

Arguments:
    n: int, number of vertices.
    edges: list of (u, v) tuples, each an undirected edge. The graph is connected and has exactly n-1 edges.

For every possible root r in 0..n-1, perform a preorder depth-first traversal of the tree rooted at r.
Visit r first. Then, for the current vertex, visit its neighbors in increasing label order, recursively visiting each neighbor's subtree before moving to the next neighbor.
Let pred_r(v) be the vertex immediately before v in this preorder list, or None if v is the root r.

For each vertex v, consider all roots r != v. Compute the tree distance between v and pred_r(v). best(v) is the minimum of those distances.
If n == 0, return []. If n == 1, return [0]. Otherwise return a list ans of length n where ans[v] == best(v).

Input size limits:
    0 <= n <= 200000
    len(edges) == n - 1
    labels are exactly 0..n-1
    The solution must handle the largest sizes in about one second.

Worked example:
    n = 4
    edges = [(0, 1), (0, 2), (0, 3)]
    return [1, 1, 1, 2]
'''

ENTRY = "tree_reroot_minimum_root_distance"


def brute(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    for lst in adj:
        lst.sort()

    if n == 0:
        return []
    if n == 1:
        return [0]

    def distance(s, t):
        dist = {s: 0}
        queue = [s]
        i = 0
        while i < len(queue):
            u = queue[i]
            i += 1
            if u == t:
                break
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u] + 1
                    queue.append(w)
        return dist[t]

    def preorder(root):
        order = []
        visited = [False] * n

        def visit(u):
            visited[u] = True
            order.append(u)
            for v in adj[u]:
                if not visited[v]:
                    visit(v)

        visit(root)
        return order

    ans = []
    for v in range(n):
        best = None
        for r in range(n):
            if r == v:
                continue
            order = preorder(r)
            idx = order.index(v)
            p = order[idx - 1]
            d = distance(v, p)
            if best is None or d < best:
                best = d
        ans.append(best)
    return ans


def gen_small(rng):
    cases = [
        (0, []),
        (1, []),
        (2, [(0, 1)]),
        (3, [(0, 1), (1, 2)]),
        (3, [(0, 1), (0, 2)]),
        (4, [(0, 1), (0, 2), (0, 3)]),
        (4, [(0, 1), (1, 2), (1, 3)]),
        (5, [(0, 1), (1, 2), (2, 3), (2, 4)]),
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)]),
        (6, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]),
        (7, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]),
        (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]),
        (8, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6), (3, 7)]),
        (8, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]),
        (6, [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5)]),
        (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]),
        (7, [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6)]),
        (8, [(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6), (4, 7)]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            j = rng.randrange(i)
            edges.append((j, i))
        cases.append((n, edges))
    return cases


def gen_large(rng):
    n = 200000
    path_edges = [(i, i + 1) for i in range(n - 1)]
    star_edges = [(0, i) for i in range(1, n)]
    tree_edges = []
    for i in range(n):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n:
            tree_edges.append((i, left))
        if right < n:
            tree_edges.append((i, right))
    return [
        (n, path_edges),
        (n, star_edges),
        (n, tree_edges),
    ]
