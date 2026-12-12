import random

SPEC = '''
tree_reroot_threshold_xor_path_count(n, edges, threshold) -> list[int]

Input:
- n: number of vertices, 1 <= n <= 2000.
- edges: list of n - 1 undirected edges [u, v, w], 0-based, forming a tree.
- w and threshold: integers with 0 <= w, threshold < 2^20.

Output:
- A list ans of length n. For each candidate root r in 0 .. n - 1, ans[r] is the number of vertices v in the tree, including r itself, such that the xor of the edge weights along the unique path from r to v is <= threshold.

Rules:
- The path xor is the xor of the weights of the edges on the unique path.
- The path from a vertex to itself has xor 0 and is counted when threshold >= 0.
- Return exactly the list of n counts, in increasing root order.

Limits:
- n may be as large as 2000.
- A correct solution must handle all three large test cases in about one second total.

Worked example:
tree_reroot_threshold_xor_path_count(3, [[0, 1, 5], [1, 2, 3]], 4)
returns [1, 2, 2].
Reason: from root 0 only vertex 0 has path xor <= 4; from root 1 vertices 1 and 2 qualify; from root 2 vertices 2 and 1 qualify.
'''

ENTRY = "tree_reroot_threshold_xor_path_count"

def brute(n, edges, threshold):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    ans = []
    for r in range(n):
        xor = [0] * n
        seen = [False] * n
        seen[r] = True
        stack = [(r, -1, 0)]
        while stack:
            u, parent, x = stack.pop()
            for v, w in adj[u]:
                if v == parent or seen[v]:
                    continue
                seen[v] = True
                nx = x ^ w
                xor[v] = nx
                stack.append((v, u, nx))
        ans.append(sum(1 for v in range(n) if xor[v] <= threshold))
    return ans

def gen_small(rng):
    tuples = [
        (1, [], 0),
        (1, [], 5),
        (2, [[0, 1, 0]], 0),
        (2, [[0, 1, 7]], 6),
        (2, [[0, 1, 7]], 7),
        (3, [[0, 1, 5], [1, 2, 3]], 4),
        (3, [[0, 1, 5], [1, 2, 3]], 6),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 0),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 6),
        (4, [[0, 1, 4], [0, 2, 4], [0, 3, 4]], 4),
        (5, [[0, 1, 3], [1, 2, 3], [2, 3, 3], [3, 4, 3]], 2),
        (5, [[0, 1, 3], [1, 2, 3], [2, 3, 3], [3, 4, 3]], 3),
        (6, [[0, 1, 6], [1, 2, 6], [2, 3, 6], [3, 4, 6], [4, 5, 6]], 5),
        (6, [[0, 1, 6], [1, 2, 6], [2, 3, 6], [3, 4, 6], [4, 5, 6]], 6),
        (7, [[0, 1, 1], [1, 2, 2], [2, 3, 4], [3, 4, 8], [4, 5, 16], [5, 6, 32]], 10),
        (7, [[0, 1, 1], [1, 2, 2], [2, 3, 4], [3, 4, 8], [4, 5, 16], [5, 6, 32]], 31),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            w = rng.randint(0, 7)
            edges.append([p, i, w])
        tuples.append((n, edges, rng.randint(0, 7)))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            w = rng.randint(0, (1 << 20) - 1)
            edges.append([p, i, w])
        tuples.append((n, edges, rng.randint(0, (1 << 20) - 1)))
    return tuples
