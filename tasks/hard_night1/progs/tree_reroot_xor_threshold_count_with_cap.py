import random

SPEC = '''
tree_reroot_xor_threshold_count_with_cap(n, edges, k)

Given an undirected tree on n nodes numbered 0..n-1, with one nonnegative integer xor value w on each edge, and a nonnegative integer cap k, compute for every possible desired root r in 0..n-1 the number of rooted leaves whose xor value along the path from r to that leaf is not exceeding k.

Signature:
    tree_reroot_xor_threshold_count_with_cap(n, edges, k) -> list of ints

Arguments:
    n: int, number of nodes, 1 <= n <= 200000.
    edges: list of length n-1, each [u, v, w], meaning an undirected edge between u and v with xor value w.
    k: int, nonnegative cap, 0 <= k < 2**30.
    Every w satisfies 0 <= w < 2**30.

Return value:
    A list ans of length n. ans[r] is the count, for the tree rooted at r, of nodes v that have no children in that rooted tree and whose path xor from r to v is <= k.
    For n = 1, node 0 is a leaf and the path xor is 0, so ans[0] is 1.
    For n > 1, the root r is not a rooted leaf.

Rules:
    - The graph formed by edges is a tree: connected and acyclic.
    - Path xor is the xor of the xor values of the edges on the unique path between the two nodes.
    - Rooted leaves are nodes with no children when the tree is rooted at r.
    - The comparison is on integer xor values, not on binary strings.

Input size limits:
    1 <= n <= 200000, edges length n-1, 0 <= w,k < 2**30.
    A correct solution must handle the largest sizes in about a second.

Worked example:
    tree_reroot_xor_threshold_count_with_cap(4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 1)
    returns [1, 2, 0, 1].
    Explanation: root 0 reaches only leaf 3 with xor 1^2^3 = 0, so ans[0] = 1. Root 1 reaches leaves 0 and 3 with xors 1 and 2^3 = 1, so ans[1] = 2. Root 2 reaches leaves 0 and 3 with xors 2^1 = 3 and 3, so ans[2] = 0. Root 3 reaches only leaf 0 with xor 3^2^1 = 0, so ans[3] = 1.
'''

ENTRY = "tree_reroot_xor_threshold_count_with_cap"


def brute(n, edges, k):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    ans = []
    for r in range(n):
        xor_to = [0] * n
        child_count = [0] * n
        stack = [(r, -1, 0)]
        xor_to[r] = 0
        while stack:
            u, p, x = stack.pop()
            for v, w in adj[u]:
                if v == p:
                    continue
                y = x ^ w
                xor_to[v] = y
                child_count[u] += 1
                stack.append((v, u, y))
        count = 0
        for v in range(n):
            if child_count[v] == 0 and xor_to[v] <= k:
                count += 1
        ans.append(count)
    return ans


def gen_small(rng):
    return [
        (1, [], 0),
        (1, [], 5),
        (2, [[0, 1, 7]], 3),
        (2, [[0, 1, 7]], 7),
        (2, [[0, 1, 7]], 8),
        (3, [[0, 1, 1], [1, 2, 1]], 0),
        (3, [[0, 1, 1], [1, 2, 1]], 1),
        (3, [[0, 1, 1], [1, 2, 1]], 2),
        (3, [[0, 1, 5], [1, 2, 3]], 6),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 0),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 6),
        (4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]], 7),
        (4, [[0, 1, 1], [0, 2, 2], [0, 3, 3]], 3),
        (4, [[0, 1, 1], [0, 2, 2], [0, 3, 3]], 2),
        (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], 4),
        (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], 0),
        (5, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2]], 0),
        (5, [[0, 1, 1], [0, 2, 2], [0, 3, 3], [0, 4, 4]], 4),
        (5, [[0, 1, 1], [0, 2, 2], [0, 3, 3], [0, 4, 4]], 3),
        (6, [[0, 1, 0], [1, 2, 0], [2, 3, 0], [3, 4, 0], [4, 5, 0]], 0),
        (6, [[0, 1, 0], [1, 2, 0], [2, 3, 0], [3, 4, 0], [4, 5, 0]], 10),
        (6, [[0, 1, 8], [1, 2, 8], [2, 3, 8], [3, 4, 8], [4, 5, 8]], 7),
        (6, [[0, 1, 8], [1, 2, 8], [2, 3, 8], [3, 4, 8], [4, 5, 8]], 8),
        (7, [[0, 1, 1], [1, 2, 2], [2, 3, 4], [3, 4, 8], [4, 5, 16], [5, 6, 32]], 31),
        (7, [[0, 1, 1], [1, 2, 2], [2, 3, 4], [3, 4, 8], [4, 5, 16], [5, 6, 32]], 63),
        (8, [[0, 1, 1], [0, 2, 2], [1, 3, 3], [1, 4, 4], [2, 5, 5], [2, 6, 6], [3, 7, 7]], 7),
    ]


def gen_large(rng):
    limit = (1 << 30) - 1
    result = []
    for _ in range(3):
        n = 200000
        edges = []
        for i in range(1, n):
            parent = rng.randrange(i)
            w = rng.randint(0, limit)
            edges.append([parent, i, w])
        k = rng.randint(0, limit)
        result.append((n, edges, k))
    return result
