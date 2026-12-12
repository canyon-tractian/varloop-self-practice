import random
import itertools
from collections import deque

SPEC = '''
tree_knapsack_xor_path_cover_cost(n, edges, node_weight, edge_label, edge_cost, prescribed, target)

Given a tree with nodes 0..n-1 and undirected edges, choose a connected subgraph that covers every prescribed node. A connected subgraph is a nonempty set S of nodes whose induced subgraph is connected; if prescribed is empty, the empty set is also allowed.

Cost of S is:
  sum(node_weight[v] for v in S)
  + sum(edge_cost[i] for edge i whose both endpoints are in S)

XOR value of S is:
  xor of edge_label[i] for edge i whose both endpoints are in S

Return the minimum cost over all connected S that cover prescribed and whose XOR value equals target. Return -1 if no such S exists.

Rules:
- n >= 1, edges has n-1 entries and connects all nodes.
- node_weight and edge_cost are integers from 0 to 10^9.
- edge_label is 0 or 1.
- target is 0 or 1.
- prescribed is a list of node indices; duplicates are ignored.
- The solution must handle n up to 2000 in about one second.

Worked example:
tree_knapsack_xor_path_cover_cost(2, [(0, 1)], [5, 7], [1], [3], [0, 1], 1)
The only connected set covering both nodes is {0, 1}. Its cost is 5 + 7 + 3 = 15 and its XOR value is 1, so the return value is 15.
'''

ENTRY = "tree_knapsack_xor_path_cover_cost"


def brute(n, edges, node_weight, edge_label, edge_cost, prescribed, target):
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))

    req = set(prescribed)
    nodes = list(range(n))
    best = None

    for size in range(len(req), n + 1):
        for combo in itertools.combinations(nodes, size):
            S = set(combo)
            if not req.issubset(S):
                continue

            if not S:
                cost = 0
                xor = 0
            else:
                start = next(iter(S))
                seen = {start}
                stack = [start]
                while stack:
                    u = stack.pop()
                    for v, _ in adj[u]:
                        if v in S and v not in seen:
                            seen.add(v)
                            stack.append(v)
                if len(seen) != len(S):
                    continue

                cost = sum(node_weight[v] for v in S)
                xor = 0
                for i, (u, v) in enumerate(edges):
                    if u in S and v in S:
                        cost += edge_cost[i]
                        xor ^= edge_label[i]

            if xor == target:
                if best is None or cost < best:
                    best = cost

    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (1, [], [4], [], [], [0], 0),
        (1, [], [4], [], [], [0], 1),
        (2, [(0, 1)], [5, 7], [1], [3], [0, 1], 1),
        (2, [(0, 1)], [5, 7], [1], [3], [0, 1], 0),
        (2, [(0, 1)], [5, 7], [0], [3], [0, 1], 0),
        (3, [(0, 1), (1, 2)], [1, 2, 3], [1, 1], [10, 20], [0, 2], 0),
        (3, [(0, 1), (1, 2)], [1, 2, 3], [1, 0], [10, 20], [0, 2], 1),
        (3, [(0, 1), (1, 2)], [1, 2, 3], [1, 1], [10, 20], [0, 2], 1),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 1, 1], [1, 1, 1], [1, 1, 1], [0, 3], 1),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 1, 1], [1, 1, 1], [1, 1, 1], [0, 3], 0),
        (3, [(0, 1), (1, 2)], [9, 9, 9], [1, 1], [100, 100], [], 0),
        (3, [(0, 1), (1, 2)], [9, 9, 9], [1, 1], [100, 100], [], 1),
        (3, [(0, 1), (1, 2)], [9, 9, 9], [1, 1], [100, 100], [0], 0),
        (5, [(0, 1), (1, 2), (2, 3), (2, 4)], [2, 3, 4, 5, 6], [0, 1, 0, 1], [1, 2, 3, 4], [0, 3, 4], 1),
        (5, [(0, 1), (1, 2), (2, 3), (2, 4)], [2, 3, 4, 5, 6], [0, 1, 0, 1], [1, 2, 3, 4], [0, 3, 4], 0),
    ]

    for _ in range(35):
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        node_weight = [rng.randint(0, 20) for _ in range(n)]
        edge_label = [rng.randint(0, 1) for _ in range(n - 1)]
        edge_cost = [rng.randint(0, 20) for _ in range(n - 1)]
        prescribed = [i for i in range(n) if rng.random() < 0.4]
        if rng.random() < 0.2:
            prescribed = []
        target = rng.randint(0, 1)
        cases.append((n, edges, node_weight, edge_label, edge_cost, prescribed, target))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        edges = []
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            edges.append((p, i))
        node_weight = [rng.randint(0, 10 ** 9) for _ in range(n)]
        edge_label = [rng.randint(0, 1) for _ in range(n - 1)]
        edge_cost = [rng.randint(0, 10 ** 9) for _ in range(n - 1)]
        prescribed = [i for i in range(n) if rng.random() < 0.05]
        if not prescribed:
            prescribed = [0]
        target = rng.randint(0, 1)
        cases.append((n, edges, node_weight, edge_label, edge_cost, prescribed, target))
    return cases
