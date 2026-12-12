import random

SPEC = '''
reroot_tree_min_xor_delay_with_depth_caps(n, edges, node_values, depth_caps)

You are given a tree with n nodes numbered 0..n-1. edges is a list of (u, v, w)
tuples, where w is a positive integer edge weight. node_values[i] is a nonnegative
integer value of node i. depth_caps[i] is a nonnegative integer cap for node i.

For a chosen root r, depth_r(v) is the distance from r to v in the tree.
A path from r to v is valid iff, for every node u on that path,
depth_r(u) <= depth_caps[u].
The delay of a path is the sum of edge weights on it.
The path is xor-connected iff the XOR of node_values[u] over all nodes u on the
path, including r and v, equals 0.

For root r, consider all valid xor-connected paths. Let D(r) be the maximum
depth_r(v) among their endpoints. If there are no such paths, the answer for r is
-1. Otherwise the answer for r is the minimum delay among valid xor-connected
paths whose endpoint depth equals D(r).

Return a list ans of length n, where ans[r] is the answer for root r.

Input size limits: 0 <= n <= 20000; edges has n-1 entries; edge weights are
1..10^9; node_values are 0..2^31-1; depth_caps are 0..n. The solution must
handle the largest sizes in about one second.

Worked example:
n = 4
edges = [(0, 1, 5), (1, 2, 7), (1, 3, 3)]
node_values = [1, 2, 3, 4]
depth_caps = [10, 10, 10, 10]
Return [12, -1, 12, -1].
'''

ENTRY = "reroot_tree_min_xor_delay_with_depth_caps"


def brute(n, edges, node_values, depth_caps):
    if n == 0:
        return []
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    ans = []
    for r in range(n):
        best_depth = -1
        best_delay = None
        stack = [(r, -1, 0, 0, node_values[r])]
        while stack:
            u, parent, depth, delay, xor = stack.pop()
            if depth <= depth_caps[u] and xor == 0:
                if depth > best_depth:
                    best_depth = depth
                    best_delay = delay
                elif depth == best_depth:
                    if best_delay is None or delay < best_delay:
                        best_delay = delay
            for v, w in adj[u]:
                if v == parent:
                    continue
                stack.append((v, u, depth + 1, delay + w, xor ^ node_values[v]))
        ans.append(-1 if best_delay is None else best_delay)
    return ans


def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [], [0], [0]),
        (1, [], [1], [0]),
        (1, [], [0], [5]),
        (2, [(0, 1, 9)], [0, 0], [0, 0]),
        (2, [(0, 1, 9)], [0, 0], [0, 1]),
        (3, [(0, 1, 1), (1, 2, 1)], [1, 1, 0], [5, 5, 5]),
        (3, [(0, 1, 2), (1, 2, 3)], [7, 7, 7], [0, 0, 0]),
        (4, [(0, 1, 1), (1, 2, 1), (1, 3, 1)], [0, 0, 0, 0], [0, 0, 0, 0]),
        (4, [(0, 1, 4), (1, 2, 5), (1, 3, 6)], [1, 2, 3, 4], [10, 10, 10, 10]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append((p, i, rng.randint(1, 20)))
        node_values = [rng.randint(0, 7) for _ in range(n)]
        depth_caps = [rng.randint(0, 4) for _ in range(n)]
        cases.append((n, edges, node_values, depth_caps))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append((p, i, rng.randint(1, 10**9)))
        node_values = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        depth_caps = [rng.randint(0, n) for _ in range(n)]
        cases.append((n, edges, node_values, depth_caps))
    return cases
