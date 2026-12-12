SPEC = '''
Task: tree_reroot_boundary_xor_minimax(n, edges)

You are given an unrooted tree with n vertices numbered 0..n-1 and n-1 undirected edges. Each edge is [u, v, w], where u and v are vertex indices and w is a nonnegative integer xor label. The graph is connected and acyclic.

Choose one edge e to be the root edge. Removing e splits the tree into two components. For a component, compute the xor of the labels of the edges inside that component; a singleton component has xor 0. The cost of e is the larger of the two component xors. Return the minimum cost over all possible choices of e. If n <= 1, return 0.

Rules:
- n is between 1 and 200000.
- edges has exactly n-1 entries.
- Each edge has u != v and 0 <= u, v < n.
- 0 <= w < 2^62.
- The graph is a tree.
- Return a single nonnegative integer.
- The solution must handle the largest inputs in about one second.

Worked example:
tree_reroot_boundary_xor_minimax(4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]])
Removing edge 0-1 gives component xor 0 on one side and xor(2, 3) = 1 on the other, cost 1. Removing edge 1-2 gives xors 1 and 3, cost 3. Removing edge 2-3 gives xors 3 and 0, cost 3. The minimum is 1.
'''

ENTRY = "tree_reroot_boundary_xor_minimax"

def brute(n, edges):
    if n <= 1:
        return 0
    adj = [[] for _ in range(n)]
    total = 0
    for i, (u, v, w) in enumerate(edges):
        adj[u].append((v, i, w))
        adj[v].append((u, i, w))
        total ^= w
    best = None
    for i, (u, v, w) in enumerate(edges):
        seen = [False] * n
        stack = [u]
        seen[u] = True
        x = 0
        while stack:
            a = stack.pop()
            for b, j, ww in adj[a]:
                if j == i or seen[b]:
                    continue
                seen[b] = True
                x ^= ww
                stack.append(b)
        other = total ^ w ^ x
        cost = x if x >= other else other
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        (1, []),
        (2, [[0, 1, 0]]),
        (2, [[0, 1, 7]]),
        (3, [[0, 1, 1], [1, 2, 1]]),
        (3, [[0, 1, 5], [1, 2, 5]]),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]]),
        (4, [[0, 1, 9], [0, 2, 9], [0, 3, 9]]),
        (4, [[0, 1, 0], [1, 2, 0], [2, 3, 0]]),
        (5, [[0, 1, 1], [1, 2, 2], [2, 3, 4], [3, 4, 8]]),
        (5, [[0, 1, 15], [1, 2, 15], [2, 3, 15], [3, 4, 15]]),
        (6, [[0, 1, 3], [1, 2, 5], [2, 3, 6], [3, 4, 9], [4, 5, 12]]),
        (7, [[0, 1, 2 ** 62 - 1], [1, 2, 2 ** 62 - 1], [2, 3, 2 ** 62 - 1], [3, 4, 2 ** 62 - 1], [4, 5, 2 ** 62 - 1], [5, 6, 2 ** 62 - 1]]),
    ]
    for _ in range(15):
        n = rng.randint(2, 8)
        edges = []
        for v in range(1, n):
            p = rng.randrange(v)
            w = rng.randint(0, 31)
            edges.append([p, v, w])
        cases.append((n, edges))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        edges = []
        for v in range(1, n):
            p = rng.randrange(v)
            w = rng.getrandbits(62)
            edges.append([p, v, w])
        cases.append((n, edges))
    return cases
