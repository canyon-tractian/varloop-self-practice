import random

SPEC = '''
graph_dominator_xor_label_query(n, edges, labels, queries)

Given a directed graph with vertices 0..n-1 and source vertex 0, answer queries about dominators.

- edges is a list of [u, v] directed edges. There are no self loops and no duplicate edges.
- labels is a list of n nonnegative integers, the xor labels of vertices.
- queries is a list of [a, b] vertex indices.
- Vertex d dominates vertex v if every path from 0 to v passes through d.
- For each query [a, b]:
  - if b is not reachable from 0, return -1;
  - otherwise if a dominates b, return labels[a];
  - otherwise return -1.
- Return a list of integers, one answer per query, in query order.

Limits: n <= 2000, len(edges) <= 6000, len(queries) <= 2000, labels are nonnegative integers up to 10^9. A correct solution must finish the largest inputs in about one second.

Worked example:
n = 4
edges = [[0, 1], [0, 2], [1, 3], [2, 3]]
labels = [5, 7, 9, 11]
queries = [[0, 3], [1, 3], [2, 3], [3, 3], [1, 2]]
returns [5, -1, -1, 11, -1]
'''

ENTRY = "graph_dominator_xor_label_query"

def brute(n, edges, labels, queries):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)

    reachable = [False] * n
    stack = [0]
    reachable[0] = True
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if not reachable[v]:
                reachable[v] = True
                stack.append(v)

    def path_avoids(a, b):
        if a == 0:
            return False
        if b == 0:
            return True
        found = False

        def dfs(u, seen):
            nonlocal found
            if found:
                return
            if u == b:
                found = True
                return
            for v in adj[u]:
                if v == a or v in seen:
                    continue
                seen.add(v)
                dfs(v, seen)
                seen.remove(v)

        dfs(0, {0})
        return found

    answers = []
    for a, b in queries:
        if not reachable[b]:
            answers.append(-1)
        elif a == b:
            answers.append(labels[a])
        elif a == 0:
            answers.append(labels[0])
        elif path_avoids(a, b):
            answers.append(-1)
        else:
            answers.append(labels[a])
    return answers

def gen_small(rng):
    cases = [
        (1, [], [0], [[0, 0]]),
        (2, [[0, 1]], [0, 0], [[0, 1], [1, 1], [1, 0]]),
        (3, [[0, 1], [1, 2]], [5, 5, 7], [[0, 2], [1, 2], [2, 2], [1, 0]]),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [5, 7, 9, 11], [[0, 3], [1, 3], [2, 3], [3, 3], [1, 2]]),
        (3, [[0, 1], [0, 2], [1, 2]], [1, 2, 3], [[0, 2], [1, 2], [2, 2], [2, 0]]),
        (4, [[0, 1], [1, 2], [2, 3], [0, 3]], [9, 9, 9, 9], [[0, 3], [1, 3], [2, 3], [3, 3], [1, 2]]),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [0, 10, 20, 30, 40], [[0, 4], [1, 4], [2, 4], [3, 4], [4, 4]]),
        (2, [], [123, 456], [[0, 1]]),
        (3, [[0, 1]], [7, 8, 9], [[0, 2], [1, 2], [2, 2]]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 2, 3, 4], [[0, 3], [1, 3], [2, 3], [3, 3], [0, 1]]),
        (5, [[0, 1], [0, 2], [0, 3], [0, 4], [1, 4], [2, 4], [3, 4]], [1, 2, 3, 4, 5], [[0, 4], [1, 4], [2, 4], [3, 4], [4, 4]]),
        (4, [[0, 1], [1, 2], [2, 3], [0, 2], [1, 3]], [2 ** 20, 0, 2 ** 20, 0], [[0, 3], [1, 3], [2, 3], [3, 3], [1, 2]]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append([i, j])
        labels = [rng.choice([0, 1, 5, 10, 2 ** 20]) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 4)):
            a = rng.randint(0, n - 1)
            b = rng.randint(0, n - 1)
            queries.append([a, b])
        cases.append((n, edges, labels, queries))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        edges = [[0, j] for j in range(1, n)]
        for i in range(n):
            for j in range(i + 1, n):
                if len(edges) >= 6000:
                    break
                if rng.random() < 0.003:
                    edges.append([i, j])
        labels = [rng.randint(0, 10 ** 9) for _ in range(n)]
        queries = []
        for _ in range(1500):
            a = rng.randint(0, n - 1)
            b = rng.randint(0, n - 1)
            queries.append([a, b])
        cases.append((n, edges, labels, queries))
    return cases
