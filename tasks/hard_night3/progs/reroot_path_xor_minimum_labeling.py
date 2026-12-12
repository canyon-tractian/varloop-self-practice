import itertools
import random

SPEC = '''
reroot_path_xor_minimum_labeling(n, edges, budget, weights)

You are given a tree with n nodes numbered 0 through n-1 and edges as a list of [u, v] pairs.
You may choose any node as the root. Each node i is assigned a label x_i in {1, 2}.
The cost of assigning label 1 to node i is 2 * weights[i], and the cost of assigning label 2 to node i is weights[i].
For every node v, consider the path from the chosen root to v. Let xor_path(v) be the bitwise xor of the labels on that path, including the root and v.
The constraint is xor_path(v) <= budget for every v.
Return the minimum possible sum of node label costs.

Input limits:
- 1 <= n <= 2000.
- edges contains exactly n - 1 undirected edges and forms a tree.
- 1 <= budget <= 3.
- weights has length n; 0 <= weights[i] <= 10^9.
- Labels are only 1 and 2.
- The solution must handle n = 2000 in about one second.

Worked example:
reroot_path_xor_minimum_labeling(2, [[0, 1]], 2, [1, 1]) == 2
Choose root 0 and labels [2, 2]. The root path xor is 2 <= 2, and the path to node 1 has xor 2 xor 2 = 0 <= 2. The cost is 1 + 1 = 2, which is minimal because each node costs at least 1.
'''

ENTRY = "reroot_path_xor_minimum_labeling"


def brute(n, edges, budget, weights):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    best = None
    for root in range(n):
        for labels in itertools.product([1, 2], repeat=n):
            xor_path = [0] * n
            visited = [False] * n
            xor_path[root] = labels[root]
            visited[root] = True
            stack = [root]
            while stack:
                u = stack.pop()
                for v in adj[u]:
                    if not visited[v]:
                        visited[v] = True
                        xor_path[v] = xor_path[u] ^ labels[v]
                        stack.append(v)
            if all(xor_path[v] <= budget for v in range(n)):
                cost = sum(weights[i] if labels[i] == 2 else 2 * weights[i] for i in range(n))
                if best is None or cost < best:
                    best = cost
    return best


def gen_small(rng):
    cases = [
        (1, [], 1, [0]),
        (1, [], 1, [5]),
        (1, [], 2, [5]),
        (1, [], 3, [5]),
        (2, [[0, 1]], 1, [1, 1]),
        (2, [[0, 1]], 2, [1, 1]),
        (2, [[0, 1]], 3, [1, 1]),
        (3, [[0, 1], [1, 2]], 1, [1, 2, 3]),
        (3, [[0, 1], [0, 2]], 2, [0, 0, 0]),
        (4, [[0, 1], [1, 2], [2, 3]], 3, [1, 1, 1, 1]),
        (4, [[0, 1], [0, 2], [0, 3]], 1, [2, 1, 3, 4]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 2, [1, 2, 1, 2, 1]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i])
        budget = rng.choice([1, 2, 3])
        weights = [rng.choice([0, 1, 2, 3]) for _ in range(n)]
        cases.append((n, edges, budget, weights))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        edges = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i])
        budget = 3
        weights = [rng.randint(1, 1000000) for _ in range(n)]
        cases.append((n, edges, budget, weights))
    return cases
