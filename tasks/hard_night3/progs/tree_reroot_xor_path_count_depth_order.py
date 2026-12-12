SPEC = '''
tree_reroot_xor_path_count_depth_order(n, edges, values, queries)

Given a tree with n nodes labeled 0..n-1, an undirected edge list edges (each edge is [u, v]), node values values[i] in [0, 15], and a list of target integers queries, return a list of integers with one answer per query.

Root the tree at node 0. depth(i) is the distance from node 0 to node i. For an ordered pair (u, v) of distinct nodes, consider it only when depth(u) < depth(v). The path xor is the xor of values[i] over all nodes on the unique path from u to v, inclusive. The answer for a target t is the number of such ordered pairs whose path xor equals t.

Input limits: 1 <= n <= 2000, len(edges) = n - 1, 0 <= values[i] < 16, 1 <= len(queries) <= 64, 0 <= target < 16. A correct solution must handle the largest inputs in about one second.

Worked example:
n = 4
edges = [[0, 1], [0, 2], [1, 3]]
values = [1, 2, 4, 8]
queries = [3, 5, 11, 10, 15, 0]
Return [1, 1, 1, 1, 1, 0]
'''

ENTRY = "tree_reroot_xor_path_count_depth_order"

def brute(n, edges, values, queries):
    from collections import deque
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    depth = [-1] * n
    depth[0] = 0
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if depth[v] < 0:
                depth[v] = depth[u] + 1
                dq.append(v)

    def path_xor(u, v):
        prev = [-1] * n
        prev[u] = u
        dq = deque([u])
        while dq:
            x = dq.popleft()
            if x == v:
                break
            for y in adj[x]:
                if prev[y] < 0:
                    prev[y] = x
                    dq.append(y)
        nodes = []
        x = v
        while x != u:
            nodes.append(x)
            x = prev[x]
        nodes.append(u)
        total = 0
        for node in nodes:
            total ^= values[node]
        return total

    answers = []
    for target in queries:
        count = 0
        for u in range(n):
            du = depth[u]
            for v in range(n):
                if u == v:
                    continue
                if depth[v] <= du:
                    continue
                if path_xor(u, v) == target:
                    count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    tuples = [
        (1, [], [7], [0, 7]),
        (2, [[0, 1]], [3, 5], [6, 0, 7]),
        (3, [[0, 1], [1, 2]], [1, 2, 4], [7, 3, 6, 0]),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 2, 4, 8], [3, 5, 7, 15, 0]),
        (5, [[0, 1], [0, 2], [1, 3], [2, 4]], [15, 0, 15, 0, 15], [15, 0, 1]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [0, 15, 0, 15, 0, 15], [15, 0]),
        (6, [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]], [8, 8, 8, 8, 8, 8], [0, 8]),
        (7, [[0, 1], [0, 2], [0, 3], [1, 4], [2, 5], [3, 6]], [1, 2, 4, 8, 15, 15, 15], [0, 1, 15]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 7)
        edges = []
        if n > 1:
            perm = list(range(n))
            rng.shuffle(perm)
            for i in range(1, n):
                v = perm[i]
                u = perm[rng.randrange(i)]
                edges.append([u, v])
        values = [rng.randrange(16) for _ in range(n)]
        queries = [rng.randrange(16) for _ in range(rng.randint(1, 3))]
        tuples.append((n, edges, values, queries))
    return tuples

def gen_large(rng):
    tuples = []
    n = 2000
    for kind in ("random", "path", "star"):
        if kind == "path":
            edges = [[i, i + 1] for i in range(n - 1)]
        elif kind == "star":
            edges = [[0, i] for i in range(1, n)]
        else:
            perm = list(range(n))
            rng.shuffle(perm)
            edges = []
            for i in range(1, n):
                v = perm[i]
                u = perm[rng.randrange(i)]
                edges.append([u, v])
        values = [rng.randrange(16) for _ in range(n)]
        queries = [rng.randrange(16) for _ in range(64)]
        tuples.append((n, edges, values, queries))
    return tuples
