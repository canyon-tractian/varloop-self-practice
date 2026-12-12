import random

SPEC = '''
tree_reroot_min_delay_with_depth_caps(n, edges, weights, caps) -> int

You are given an unrooted tree with n 0-based nodes. `edges` is a list of n-1 undirected edges, each given as a tuple `(u, v)`. `weights` is a list of n nonnegative integers. `caps` is a list of n nonnegative integers.

For a candidate root `r`, compute the depth of every node as its distance from `r`. A node `v` is reachable from `r` iff `depth(v) <= caps[v]`. The delay of root `r` is the bitwise xor of `weights[v]` over all reachable nodes `v`. The function returns the minimum delay over all possible roots `r`. If `n == 0`, return `0`.

Limits: `0 <= n <= 200000`; `0 <= weights[i], caps[i] <= 10**9`; the tree has no cycles and no multiple edges. A correct solution must handle the largest inputs in about one second.

Worked example:
`tree_reroot_min_delay_with_depth_caps(3, [(0, 1), (1, 2)], [1, 2, 4], [0, 1, 5]) == 6`

Root 0 gives delay `1 ^ 2 ^ 4 = 7`. Root 1 gives reachable nodes 1 and 2, delay `2 ^ 4 = 6`. Root 2 gives reachable nodes 2 and 1, delay `4 ^ 2 = 6`. The minimum is `6`.
'''

ENTRY = "tree_reroot_min_delay_with_depth_caps"

def brute(n, edges, weights, caps):
    if n == 0:
        return 0
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    best = None
    for r in range(n):
        depth = [-1] * n
        depth[r] = 0
        stack = [r]
        delay = 0
        while stack:
            v = stack.pop()
            if depth[v] <= caps[v]:
                delay ^= weights[v]
            for to in adj[v]:
                if depth[to] == -1:
                    depth[to] = depth[v] + 1
                    stack.append(to)
        if best is None or delay < best:
            best = delay
    return best

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [], [5], [0]),
        (1, [], [7], [3]),
        (2, [(0, 1)], [1, 2], [0, 0]),
        (2, [(0, 1)], [3, 3], [1, 1]),
        (3, [(0, 1), (1, 2)], [1, 2, 4], [0, 1, 5]),
        (3, [(0, 1), (0, 2)], [5, 6, 7], [0, 0, 0]),
        (4, [(0, 1), (1, 2), (2, 3)], [0, 0, 0, 0], [10, 10, 10, 10]),
        (4, [(0, 1), (0, 2), (0, 3)], [9, 9, 9, 9], [0, 1, 2, 3]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 2, 3, 4, 5], [0, 0, 0, 0, 0]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [8, 8, 8, 8, 8], [4, 4, 4, 4, 4]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [2, 4, 8, 16, 32, 64], [0, 1, 2, 3, 4, 5]),
        (3, [(0, 1), (0, 2)], [1, 2, 3], [5, 5, 5]),
        (4, [(0, 1), (1, 2), (1, 3)], [1, 2, 3, 4], [2, 2, 2, 2]),
        (7, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)], [1, 2, 3, 4, 5, 6, 7], [0, 1, 2, 3, 4, 5, 6]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            edges.append((i, rng.randrange(i)))
        weights = [rng.randrange(16) for _ in range(n)]
        caps = [rng.randrange(4) for _ in range(n)]
        cases.append((n, edges, weights, caps))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        edges = []
        for i in range(1, n):
            edges.append((i, rng.randrange(i)))
        weights = [rng.randrange(1 << 30) for _ in range(n)]
        caps = [rng.randrange(4) for _ in range(n)]
        cases.append((n, edges, weights, caps))
    return cases
