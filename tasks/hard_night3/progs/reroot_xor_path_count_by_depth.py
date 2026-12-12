SPEC = '''reroot_xor_path_count_by_depth(n, edges, values, threshold)
Given an undirected tree with n nodes labeled 0..n-1 and edges list of [u, v], values list length n of integers in {0, 1, 2, 3}, and threshold integer in {0, 1, 2, 3}. For every possible root r in 0..n-1, compute for every node v the XOR of values along the unique path from r to v, including r and v, and the parity of the number of edges on that path. Count nodes v whose path XOR is <= threshold, split by depth parity: even depth means an even number of edges from r, odd depth means an odd number of edges from r. Return a list of length n, where entry r is the tuple (even_le, odd_le).
Limits: n up to 30000; values and threshold are in {0,1,2,3}; edges describe a connected acyclic undirected graph. The solution must handle the largest sizes in about a second.
Worked example: n=3, edges=[[0,1],[1,2]], values=[1,2,3], threshold=1.
For root 0: path xors are node0=1, node1=1^2=3, node2=1^2^3=0; depths are 0,1,2. Nodes with xor <= 1 are node0 (even) and node2 (even), so entry 0 is (2, 0).
For root 1: path xors are node1=2, node0=2^1=3, node2=2^3=1; depths are 0,1,1. Only node2 has xor <= 1 and odd depth, so entry 1 is (0, 1).
For root 2: path xors are node2=3, node1=3^2=1, node0=3^2^1=0; depths are 0,1,2. Nodes with xor <= 1 are node1 (odd) and node0 (even), so entry 2 is (1, 1).
Return [(2, 0), (0, 1), (1, 1)].'''
ENTRY = "reroot_xor_path_count_by_depth"

def brute(n, edges, values, threshold):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    out = []
    for r in range(n):
        depth = [-1] * n
        x = [0] * n
        stack = [(r, -1, 0, values[r])]
        while stack:
            u, p, d, val = stack.pop()
            if depth[u] != -1:
                continue
            depth[u] = d
            x[u] = val
            for v in adj[u]:
                if v == p:
                    continue
                stack.append((v, u, d + 1, val ^ values[v]))
        even = 0
        odd = 0
        for v in range(n):
            if x[v] <= threshold:
                if depth[v] % 2 == 0:
                    even += 1
                else:
                    odd += 1
        out.append((even, odd))
    return out

def gen_small(rng):
    cases = [
        (0, [], [], 0),
        (1, [], [0], 0),
        (1, [], [3], 3),
        (1, [], [2], 1),
        (2, [[0, 1]], [0, 0], 0),
        (2, [[0, 1]], [3, 3], 3),
        (2, [[0, 1]], [1, 2], 1),
        (2, [[0, 1]], [1, 2], 3),
        (3, [[0, 1], [1, 2]], [1, 2, 3], 1),
        (3, [[0, 1], [0, 2]], [0, 1, 2], 2),
        (4, [[0, 1], [1, 2], [1, 3]], [1, 1, 1, 1], 0),
        (4, [[0, 1], [1, 2], [1, 3]], [3, 3, 3, 3], 3),
        (5, [[0, 1], [1, 2], [2, 3], [2, 4]], [0, 1, 2, 3, 0], 1),
        (5, [[0, 1], [0, 2], [0, 3], [0, 4]], [1, 2, 3, 1, 2], 2),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [0, 1, 2, 3, 0, 1], 1),
        (6, [[0, 1], [0, 2], [1, 3], [2, 4], [3, 5]], [2, 1, 3, 0, 2, 1], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i])
        values = [rng.randint(0, 3) for _ in range(n)]
        threshold = rng.randint(0, 3)
        cases.append((n, edges, values, threshold))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i])
        values = [rng.randint(0, 3) for _ in range(n)]
        threshold = rng.randint(0, 3)
        cases.append((n, edges, values, threshold))
    return cases
