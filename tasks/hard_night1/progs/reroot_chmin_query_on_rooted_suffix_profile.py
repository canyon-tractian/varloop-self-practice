SPEC = '''
reroot_chmin_query_on_rooted_suffix_profile(n, edges, a, ops)

You are given a tree with n nodes numbered 0..n-1 and a list `edges` of n-1 undirected edges. Initially the tree is rooted at node 0. Each node i has a nonnegative integer requirement `a[i]`.

The input `ops` is a list of operations, applied in order. Each operation is a list:
- ["chmin", l, r, x]: for every node i with l <= i <= r (0-based inclusive), set a[i] = min(a[i], x).
- ["reroot", u]: change the current root of the tree to node u. The undirected tree does not change.
- ["query", i]: answer a query for node i.

For a query node i, consider the subtree of i after the current rooting: the nodes reachable from i by moving away from the current root, excluding i itself. Find the minimum k >= 1 such that there is a path from i to a descendant j with exactly k edges and a[j] <= a[i]. Return k. If no such descendant exists, return -1.

Return a list of integers: the answers to all "query" operations, in the order they were asked.

Limits: 1 <= n <= 200000, 0 <= len(ops) <= 200000, 0 <= a[i] <= 1000000000, 0 <= x <= 1000000000, and edges is a valid tree. A solution must handle the largest sizes in about one second.

Worked example:
reroot_chmin_query_on_rooted_suffix_profile(
    3,
    [[0, 1], [1, 2]],
    [5, 1, 5],
    [["query", 0], ["chmin", 0, 2, 1], ["query", 0], ["query", 1], ["query", 2], ["reroot", 2], ["query", 0]]
)
returns [1, 1, 1, -1, -1].
'''

ENTRY = "reroot_chmin_query_on_rooted_suffix_profile"

def brute(n, edges, a, ops):
    from collections import deque
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    a = list(a)
    root = 0
    answers = []
    for op in ops:
        if op[0] == "chmin":
            _, l, r, x = op
            for i in range(l, r + 1):
                if a[i] > x:
                    a[i] = x
        elif op[0] == "reroot":
            root = op[1]
        elif op[0] == "query":
            i = op[1]
            parent = [-1] * n
            parent[root] = -2
            stack = [root]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if parent[v] == -1:
                        parent[v] = u
                        stack.append(v)
            dist = [-1] * n
            dist[i] = 0
            dq = deque([i])
            found = -1
            while dq:
                u = dq.popleft()
                for v in adj[u]:
                    if u != root and v == parent[u]:
                        continue
                    if dist[v] != -1:
                        continue
                    dist[v] = dist[u] + 1
                    if a[v] <= a[i]:
                        found = dist[v]
                        break
                    dq.append(v)
                if found != -1:
                    break
            answers.append(found)
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        (1, [], [5], []),
        (1, [], [5], [["query", 0]]),
        (2, [[0, 1]], [3, 7], [["query", 0], ["query", 1]]),
        (2, [[0, 1]], [3, 7], [["reroot", 1], ["query", 0], ["query", 1]]),
        (3, [[0, 1], [1, 2]], [9, 9, 9], [["query", 0], ["query", 1], ["query", 2]]),
        (3, [[0, 1], [1, 2]], [5, 1, 5], [["chmin", 0, 2, 1], ["query", 0], ["query", 1], ["query", 2]]),
        (4, [[0, 1], [0, 2], [2, 3]], [4, 4, 4, 4], [["query", 0], ["query", 2], ["query", 3]]),
        (4, [[0, 1], [0, 2], [2, 3]], [8, 2, 7, 6], [["chmin", 0, 3, 3], ["query", 0], ["query", 2], ["query", 3]]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 3, 4, 5], [["query", 0], ["query", 2], ["query", 4]]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [5, 4, 3, 2, 1], [["query", 0], ["query", 4]]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [2, 2, 2, 2, 2, 2], [["query", 0], ["query", 5]]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [1, 2, 3, 4, 5, 6], [["chmin", 1, 4, 10], ["query", 0], ["query", 5]]),
        (7, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [7, 6, 5, 4, 3, 2, 1], [["query", 0], ["query", 6]]),
        (7, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [1, 1, 1, 1, 1, 1, 1], [["reroot", 3], ["query", 0], ["query", 6]]),
        (8, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]], [8, 7, 6, 5, 4, 3, 2, 1], [["query", 0], ["query", 7]]),
        (8, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]], [1, 8, 1, 8, 1, 8, 1, 8], [["query", 0], ["query", 3], ["query", 7]]),
        (9, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8]], [9, 8, 7, 6, 5, 4, 3, 2, 1], [["query", 0], ["query", 8]]),
        (9, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8]], [1, 2, 3, 4, 5, 6, 7, 8, 9], [["chmin", 2, 6, 100], ["query", 0], ["query", 8]]),
        (10, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9]], [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [["query", 0], ["query", 9]]),
        (10, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9]], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [["reroot", 5], ["query", 0], ["query", 9]]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 9)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append([p, i])
        a = [rng.randint(0, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            t = rng.choice(["chmin", "reroot", "query"])
            if t == "chmin":
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(0, 6)
                ops.append(["chmin", l, r, x])
            elif t == "reroot":
                ops.append(["reroot", rng.randint(0, n - 1)])
            else:
                ops.append(["query", rng.randint(0, n - 1)])
        cases.append((n, edges, a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        edges = [[i - 1, i] for i in range(1, n)]
        a = [rng.randint(0, 1000000000) for _ in range(n)]
        ops = []
        for _ in range(200000):
            t = rng.choice(["chmin", "reroot", "query"])
            if t == "chmin":
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(0, 1000000000)
                ops.append(["chmin", l, r, x])
            elif t == "reroot":
                ops.append(["reroot", rng.randint(0, n - 1)])
            else:
                ops.append(["query", rng.randint(0, n - 1)])
        cases.append((n, edges, a, ops))
    return cases
