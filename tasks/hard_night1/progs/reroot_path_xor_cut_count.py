import random

SPEC = '''
reroot_path_xor_cut_count(n, edges, weights, targets)

You are given a tree with n vertices numbered 0..n-1 and n-1 undirected edges. Each vertex i has an integer weight weights[i]. Each vertex i has a requested XOR value targets[i].

A cut is a single edge e=(u,v). Removing e splits the tree into two connected components. For a fixed vertex v, let comp(v,e) be the component of the tree after removing e that contains v. Define xor_comp(v,e) as the XOR of weights[i] over all i in comp(v,e).

Return a list ans of length n, where ans[v] is the number of edges e (0 <= e < n-1) such that xor_comp(v,e) == targets[v].

Rules:
- n >= 1; edges has length n-1; the graph is a tree.
- 0 <= weights[i], targets[i] < 2^20.
- n may be as large as 200000. The solution must handle the largest sizes in about a second.
- Return a list of n Python integers.

Example:
n=3, edges=[[0,1],[1,2]], weights=[1,2,3], targets=[1,3,1].
For v=0: cutting edge 0 gives component {0} with XOR 1, matching target 1; cutting edge 1 gives component {0,1} with XOR 3, not matching. ans[0]=1.
For v=1: cutting edge 0 gives component {1,2} with XOR 1, not matching target 3; cutting edge 1 gives component {0,1} with XOR 3, matching. ans[1]=1.
For v=2: cutting edge 0 gives component {1,2} with XOR 1, matching target 1; cutting edge 1 gives component {2} with XOR 3, not matching. ans[2]=1.
Return [1,1,1].
'''

ENTRY = "reroot_path_xor_cut_count"

def brute(n, edges, weights, targets):
    adj = [[] for _ in range(n)]
    for eid, (u, v) in enumerate(edges):
        adj[u].append((v, eid))
        adj[v].append((u, eid))

    ans = []
    for v in range(n):
        count = 0
        for e in range(len(edges)):
            seen = [False] * n
            stack = [v]
            seen[v] = True
            x = 0
            while stack:
                u = stack.pop()
                x ^= weights[u]
                for w, eid in adj[u]:
                    if eid == e:
                        continue
                    if not seen[w]:
                        seen[w] = True
                        stack.append(w)
            if x == targets[v]:
                count += 1
        ans.append(count)
    return ans

def gen_small(rng):
    tuples = [
        (1, [], [0], [0]),
        (1, [], [(1 << 20) - 1], [(1 << 20) - 1]),
        (2, [[0, 1]], [0, 0], [0, 0]),
        (2, [[0, 1]], [5, 7], [12, 12]),
        (3, [[0, 1], [1, 2]], [1, 2, 3], [1, 3, 1]),
        (3, [[0, 1], [1, 2]], [0, 0, 0], [0, 0, 0]),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 2, 3, 4], [1, 2, 3, 4]),
        (4, [[0, 1], [1, 2], [2, 3]], [15, 15, 15, 15], [0, 0, 0, 0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 2, 4, 8, 16], [0, 0, 0, 0, 0]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [7] * 6, [7] * 6),
        (7, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [(1 << 20) - 1] * 7, [(1 << 20) - 1] * 7),
        (8, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]], [0] * 8, [(1 << 20) - 1] * 8),
    ]
    for _ in range(20):
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            j = rng.randrange(i)
            edges.append([j, i])
        weights = [rng.randrange(0, 17) for _ in range(n)]
        targets = [rng.randrange(0, 17) for _ in range(n)]
        tuples.append((n, edges, weights, targets))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        edges = []
        for i in range(1, n):
            j = rng.randrange(i)
            edges.append([j, i])
        weights = [rng.randrange(0, 1 << 20) for _ in range(n)]
        targets = [rng.randrange(0, 1 << 20) for _ in range(n)]
        tuples.append((n, edges, weights, targets))
    return tuples
