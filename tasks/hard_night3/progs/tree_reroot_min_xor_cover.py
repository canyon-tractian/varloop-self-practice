import collections

SPEC = '''
tree_reroot_min_xor_cover(n, edges, weights, subtrees)

You are given an undirected tree on nodes 0..n-1, given by n-1 undirected edges, and a nonnegative integer weight for every node. You are also given a family of subtrees, each given as a list of node labels; every listed subtree is connected in the given tree.

Choose any node r as the new root of the tree. In the r-rooted tree, for a stated subtree S, let B(S, r) be the set of nodes that are ancestors of some node in S, including S itself. The cost of S under r is the bitwise xor of the weights of nodes in B(S, r). The total cost under r is the bitwise xor of the costs of all stated subtrees. Return the minimum total cost over all possible choices of r.

The function must return an integer.

Input size limits: n up to 2000; edges has n-1 entries; weights has length n with values 0..255; subtrees has at most 100 entries; the total size of all subtrees is at most 3000; each subtree is nonempty and connected. A solution must handle the largest sizes in about a second.

Worked example:
tree_reroot_min_xor_cover(3, [(0, 1), (1, 2)], [1, 2, 4], [[0, 1], [1, 2]]) == 1
'''

ENTRY = "tree_reroot_min_xor_cover"

def brute(n, edges, weights, subtrees):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    best = None
    for r in range(n):
        parent = [-1] * n
        depth = [0] * n
        parent[r] = r
        stack = [r]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    stack.append(v)

        total = 0
        for S in subtrees:
            b = set()
            for s in S:
                x = s
                while True:
                    b.add(x)
                    if x == r:
                        break
                    x = parent[x]
            cost = 0
            for v in b:
                cost ^= weights[v]
            total ^= cost

        if best is None or total < best:
            best = total

    if best is None:
        return 0
    return best

def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [], [7], []),
        (1, [], [7], [[0]]),
        (2, [(0, 1)], [1, 2], [[0, 1]]),
        (2, [(0, 1)], [1, 2], [[0], [1]]),
        (3, [(0, 1), (1, 2)], [1, 2, 4], [[0, 1, 2]]),
        (3, [(0, 1), (1, 2)], [1, 2, 4], [[0, 1], [1, 2]]),
        (4, [(0, 1), (0, 2), (0, 3)], [1, 2, 4, 8], [[0, 1], [0, 2], [0, 3]]),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 2, 4, 8], [[0, 1, 2, 3]]),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 2, 4, 8], [[0, 1], [2, 3]]),
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)], [1, 2, 4, 8, 16], [[0, 1, 2], [0, 3, 4]]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 2, 4, 8, 16], [[0, 1, 2, 3, 4]]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [0, 0, 0, 0, 0], [[0, 1], [2, 3]]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 2, 4, 8, 16, 32], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]),
    ]

    for _ in range(30):
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        weights = [rng.randint(0, 15) for _ in range(n)]
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        subtrees = []
        for _ in range(rng.randint(0, 3)):
            start = rng.randrange(n)
            size = rng.randint(1, n)
            dq = collections.deque([start])
            seen = {start}
            order = [start]
            while dq:
                u = dq.popleft()
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        dq.append(v)
                        order.append(v)
            subtrees.append(order[:size])

        tuples.append((n, edges, weights, subtrees))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        weights = [rng.randint(0, 255) for _ in range(n)]
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        subtrees = []
        for _ in range(100):
            start = rng.randrange(n)
            size = rng.randint(1, 30)
            dq = collections.deque([start])
            seen = {start}
            order = [start]
            while dq:
                u = dq.popleft()
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        dq.append(v)
                        order.append(v)
            subtrees.append(order[:size])

        tuples.append((n, edges, weights, subtrees))
    return tuples
