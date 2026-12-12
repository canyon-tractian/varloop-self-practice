SPEC = '''
kth_xor_labeled_shortest_paths(n, edges, labels, start, end, k)

Given a directed graph with nodes 0..n-1, return the k smallest path costs from start to end.

Rules:
- n is a positive integer.
- labels is a list of length n of nonnegative integers.
- edges is a list of [u, v] directed edges. There are no duplicate edges.
- The graph is a directed acyclic graph.
- The weight of edge u -> v is labels[u] XOR labels[v].
- The cost of a path is the sum of the weights of its edges.
- Return a list of integers: the k smallest path costs from start to end, sorted ascending.
- Distinct paths with equal cost are returned with multiplicity.
- If fewer than k paths from start to end exist, return all path costs sorted ascending.
- If no path from start to end exists, return [].
- If start == end, return [0].
- k is a positive integer.

Input size limits:
- n <= 160
- number of edges <= 2800
- k <= 50
- labels are nonnegative integers below 2^20
The solution must handle the largest allowed inputs in about a second.

Worked example:
kth_xor_labeled_shortest_paths(4, [[0, 1], [0, 2], [1, 3], [2, 3]], [0, 1, 2, 3], 0, 3, 2)
returns [3, 3]
because the two paths have costs 1 + (1 XOR 3) = 3 and 2 + (2 XOR 3) = 3.
'''

ENTRY = "kth_xor_labeled_shortest_paths"

def brute(n, edges, labels, start, end, k):
    adj = [[] for _ in range(n)]
    for edge in edges:
        u, v = edge
        adj[u].append((v, labels[u] ^ labels[v]))

    costs = []
    stack = [(start, 0, [start])]
    while stack:
        node, cost, path = stack.pop()
        if node == end:
            costs.append(cost)
            continue
        for v, w in adj[node]:
            if v not in path:
                stack.append((v, cost + w, path + [v]))
    costs.sort()
    return costs[:k]

def gen_small(rng):
    return [
        (1, [], [5], 0, 0, 1),
        (1, [], [0], 0, 0, 3),
        (2, [], [7, 8], 0, 1, 1),
        (2, [[0, 1]], [1, 1], 0, 1, 1),
        (2, [[0, 1]], [1, 2], 0, 1, 5),
        (3, [[0, 1], [1, 2]], [0, 0, 0], 0, 2, 1),
        (3, [[0, 1], [1, 2]], [1, 2, 3], 0, 2, 1),
        (3, [[0, 1], [0, 2], [1, 2]], [0, 1, 1], 0, 2, 2),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [0, 1, 2, 3], 0, 3, 2),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [0, 1, 2, 0], 0, 3, 2),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [0, 1, 2, 3, 4], 0, 4, 2),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [0, 1, 2, 3, 4], 0, 4, 1),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [0, 0, 0, 0], 0, 3, 2),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [0, 1, 2, 3], 0, 3, 5),
        (6, [[0, 1], [0, 2], [1, 3], [2, 3], [1, 4], [2, 4], [3, 5], [4, 5]], [0, 1, 2, 3, 4, 5], 0, 5, 2),
        (6, [[0, 1], [0, 2], [1, 3], [2, 3], [1, 4], [2, 4], [3, 5], [4, 5]], [0, 1, 2, 3, 4, 5], 0, 5, 10),
        (3, [[0, 1], [1, 2], [0, 2]], [0, 1, 2], 0, 2, 2),
        (3, [[0, 1], [1, 2], [0, 2]], [0, 1, 2], 0, 2, 1),
        (4, [[0, 1], [0, 2], [0, 3]], [0, 1, 2, 3], 0, 3, 1),
        (4, [[0, 1], [0, 2], [0, 3]], [0, 1, 2, 3], 0, 3, 2),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [0, 1, 2, 3, 4], 0, 4, 1),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [0, 1, 2, 3, 4], 0, 4, 3),
        (2, [[0, 1]], [2 ** 31 - 1, 2 ** 31], 0, 1, 1),
        (2, [[0, 1]], [2 ** 31 - 1, 2 ** 31 - 1], 0, 1, 1),
        (3, [[0, 1], [1, 2]], [2 ** 31 - 1, 2 ** 31 - 1, 2 ** 31 - 1], 0, 2, 1),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [0, 0, 0, 0], 0, 3, 2),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [5, 5, 5, 5], 0, 3, 2),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [1, 2, 3, 4], 0, 3, 2),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [0, 1, 2, 3, 4], 0, 4, 3),
        (6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [4, 5]], [0, 1, 2, 3, 4, 5], 0, 5, 2),
    ]

def gen_large(rng):
    result = []
    layers = 8
    size = 20
    n = layers * size
    for _ in range(3):
        labels = [rng.randrange(0, 1 << 20) for _ in range(n)]
        edges = []
        for li in range(layers - 1):
            lo = li * size
            hi = (li + 1) * size
            for i in range(lo, hi):
                for j in range(hi, hi + size):
                    edges.append([i, j])
        result.append((n, edges, labels, 0, n - 1, 50))
    return result
