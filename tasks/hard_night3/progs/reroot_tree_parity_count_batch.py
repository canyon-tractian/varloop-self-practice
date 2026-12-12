SPEC = '''
reroot_tree_parity_count_batch(n, edges, labels, root, queries)

You are given an undirected tree on n nodes numbered 0..n-1. edges is a list of n-1 undirected edges as (a, b). labels is a list of n bits. root is one node.

Root the tree at root. A leaf is a node with no children in the rooted tree; if n == 1, root is a leaf. For a node v, consider every path from v to every leaf in the rooted tree. The xor of labels along a path includes both endpoints. For a query (v, p), where p is a bit, count how many such paths have xor equal to p.

Return a list of integers, one per query in the same order.

Rules:
- labels[i] is 0 or 1.
- queries may contain repeated nodes with different p values; answer each independently.
- xor is bitwise xor of the labels on the path.
- n can be up to 200000, |edges| = n - 1, |queries| can be up to 200000.
- The solution must handle the largest sizes in about a second.

Worked example:
n = 4
edges = [(0, 1), (0, 2), (2, 3)]
labels = [1, 0, 1, 1]
root = 0
queries = [(0, 1), (0, 0), (1, 0), (2, 0), (3, 1)]
Return [2, 0, 1, 1, 1].
'''

ENTRY = "reroot_tree_parity_count_batch"

def brute(n, edges, labels, root, queries):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)

    parent = [-1] * n
    children = [[] for _ in range(n)]
    parent[root] = root
    stack = [root]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v == parent[u]:
                continue
            if parent[v] == -1:
                parent[v] = u
                children[u].append(v)
                stack.append(v)

    def paths_from(v):
        if not children[v]:
            yield [v]
            return
        for c in children[v]:
            for p in paths_from(c):
                yield [v] + p

    def path_xor(path):
        x = 0
        for i in path:
            x ^= labels[i]
        return x

    ans = []
    for v, p in queries:
        cnt = 0
        for path in paths_from(v):
            if path_xor(path) == p:
                cnt += 1
        ans.append(cnt)
    return ans

def gen_small(rng):
    cases = [
        (1, [], [0], 0, [(0, 0), (0, 1)]),
        (1, [], [1], 0, [(0, 0), (0, 1)]),
        (2, [(0, 1)], [0, 0], 0, [(0, 0), (1, 0)]),
        (2, [(0, 1)], [1, 1], 0, [(0, 0), (1, 1)]),
        (3, [(0, 1), (0, 2)], [1, 1, 1], 0, [(0, 0), (0, 1), (1, 1), (2, 1)]),
        (4, [(0, 1), (0, 2), (2, 3)], [1, 0, 1, 1], 0, [(0, 1), (0, 0), (1, 0), (2, 0), (3, 1)]),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 1, 1], 0, [(0, 0), (1, 1), (2, 0), (3, 1)]),
        (5, [(0, 1), (1, 2), (2, 3), (2, 4)], [0, 1, 0, 1, 0], 2, [(2, 0), (2, 1), (3, 1), (4, 0), (0, 1)]),
        (5, [(0, 1), (0, 2), (1, 3), (1, 4)], [1, 1, 0, 0, 1], 0, [(0, 0), (0, 1), (1, 1), (3, 0), (4, 1)]),
        (6, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)], [1, 0, 1, 1, 0, 0], 1, [(1, 0), (1, 1), (3, 1), (4, 0), (5, 0), (0, 1)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append((p, i))
        labels = [rng.randint(0, 1) for _ in range(n)]
        root = rng.randrange(n)
        queries = []
        for _ in range(rng.randint(1, 4)):
            queries.append((rng.randrange(n), rng.randint(0, 1)))
        cases.append((n, edges, labels, root, queries))
    return cases

def gen_large(rng):
    cases = []
    n = 200000
    for _ in range(3):
        edges = [(i, i + 1) for i in range(n - 1)]
        labels = [rng.randint(0, 1) for _ in range(n)]
        root = 0
        queries = [(i, 0) for i in range(n)]
        cases.append((n, edges, labels, root, queries))
    return cases
