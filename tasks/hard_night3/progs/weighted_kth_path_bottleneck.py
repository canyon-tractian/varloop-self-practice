import random

SPEC = '''
weighted_kth_path_bottleneck(n, edges, s, t, k, min_hops)

You are given a weighted directed acyclic graph with nodes 0..n-1, source s and sink t (s != t), and a list of directed edges. Each edge is a triple (u, v, w), meaning a directed edge from u to v with positive integer weight w. The graph is guaranteed to be acyclic.

A path from s to t has:
- hop count: the number of edges on the path;
- bottleneck: the minimum edge weight on the path.

Consider only s-t paths whose hop count is at least min_hops. Let the bottlenecks of those paths be sorted in descending order. Return the kth largest bottleneck value. If fewer than k qualifying paths exist, return None. k is a positive integer and 0 <= min_hops <= n - 1.

Return value: an integer bottleneck weight, or None.

Input size limits:
- 2 <= n <= 250
- 0 <= len(edges) <= 2500
- edge weights are positive integers up to 10**9
- s and t are distinct nodes
- k is a positive integer
- min_hops is an integer between 0 and n - 1
- The solution must handle the largest sizes in about one second.

Worked example:
weighted_kth_path_bottleneck(4, [(0, 1, 5), (1, 3, 5), (0, 2, 9), (2, 3, 9)], 0, 3, 2, 2) == 5

Reason: the two s-t paths are 0-1-3 with bottleneck 5 and 0-2-3 with bottleneck 9. Both have hop count 2, which satisfies min_hops = 2. The bottlenecks are [9, 5]; the 2nd largest is 5.
'''

ENTRY = "weighted_kth_path_bottleneck"


def brute(n, edges, s, t, k, min_hops):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    bottlenecks = []

    def dfs(u, hops, bottleneck):
        if u == t:
            if hops >= min_hops:
                bottlenecks.append(bottleneck)
            return
        for v, w in adj[u]:
            dfs(v, hops + 1, min(bottleneck, w))

    dfs(s, 0, float("inf"))

    if k <= 0:
        return None
    if len(bottlenecks) < k:
        return None
    bottlenecks.sort(reverse=True)
    return bottlenecks[k - 1]


def gen_small(rng):
    return [
        (2, [], 0, 1, 1, 1),
        (2, [(0, 1, 1)], 0, 1, 1, 1),
        (2, [(0, 1, 10 ** 9)], 0, 1, 1, 1),
        (2, [(0, 1, 7)], 0, 1, 2, 1),
        (2, [(0, 1, 7)], 0, 1, 1, 2),
        (2, [(0, 1, 7)], 0, 1, 1, 0),
        (3, [(0, 1, 5), (1, 2, 9)], 0, 2, 1, 2),
        (3, [(0, 1, 5), (1, 2, 9)], 0, 2, 1, 1),
        (3, [(0, 1, 5), (1, 2, 9)], 0, 2, 1, 3),
        (4, [(0, 1, 5), (1, 3, 5), (0, 2, 5), (2, 3, 5)], 0, 3, 2, 2),
        (4, [(0, 1, 5), (1, 3, 5), (0, 2, 9), (2, 3, 9)], 0, 3, 1, 2),
        (4, [(0, 1, 5), (1, 3, 5), (0, 2, 9), (2, 3, 9)], 0, 3, 2, 2),
        (4, [(0, 1, 5), (1, 3, 5), (0, 2, 9), (2, 3, 9)], 0, 3, 3, 2),
        (4, [(0, 2, 50), (0, 1, 100), (1, 2, 1)], 0, 2, 1, 2),
        (4, [(0, 2, 50), (0, 1, 100), (1, 2, 1)], 0, 2, 1, 1),
        (4, [(0, 2, 50), (0, 1, 100), (1, 2, 1)], 0, 2, 2, 1),
        (4, [(0, 1, 1), (1, 2, 10 ** 9), (2, 3, 5), (0, 3, 7)], 0, 3, 1, 2),
        (5, [(0, 1, 3), (1, 2, 4), (2, 4, 5), (0, 2, 6), (2, 3, 7), (3, 4, 8), (0, 3, 9)], 0, 4, 2, 2),
        (5, [(0, 1, 8), (1, 2, 8), (2, 3, 8), (3, 4, 8)], 0, 4, 1, 4),
        (5, [(0, 1, 8), (1, 2, 8), (2, 3, 8), (3, 4, 8)], 0, 4, 1, 5),
        (5, [(0, 1, 8), (1, 2, 8), (2, 3, 8), (3, 4, 8)], 0, 4, 1, 3),
        (6, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (0, 5, 100)], 0, 5, 1, 5),
        (6, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (0, 5, 100)], 0, 5, 1, 1),
        (6, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (0, 5, 100)], 0, 5, 2, 1),
        (6, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (3, 4, 2), (4, 5, 2), (0, 5, 100)], 0, 5, 2, 5),
        (7, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 4, 4), (4, 5, 4), (5, 6, 4), (0, 6, 9)], 0, 6, 1, 6),
        (7, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 4, 4), (4, 5, 4), (5, 6, 4), (0, 6, 9)], 0, 6, 1, 1),
        (7, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 4, 4), (4, 5, 4), (5, 6, 4), (0, 6, 9)], 0, 6, 2, 1),
        (7, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 4, 4), (4, 5, 4), (5, 6, 4), (0, 6, 9)], 0, 6, 2, 6),
        (8, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1), (6, 7, 1), (0, 7, 10 ** 9)], 0, 7, 1, 7),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        s, t = 0, n - 1
        edges = []
        for u in range(n - 1):
            for v in range(u + 1, min(n, u + 11)):
                edges.append((u, v, rng.randint(1, 10 ** 9)))
        cases.append((n, edges, s, t, 1000, 100))
    return cases
