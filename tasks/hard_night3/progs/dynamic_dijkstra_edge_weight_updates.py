import random

SPEC = '''
dynamic_dijkstra_edge_weight_updates(n, initial_edges, updates, queries)

You are given a directed weighted graph with vertices 0, 1, ..., n-1.
initial_edges is a list of [u, v, w], where 0 <= u, v < n and w is a nonnegative integer edge weight.
All initial edges are unique by (u, v).
updates is a list of operations applied in order before any query is answered:
  ["edge", u, v, w] sets the weight of edge u -> v to w, inserting the edge if it does not exist;
  ["vertex", v, w] sets the weight of vertex v to w.
queries is a list of [s, t].
Vertex weights initially are 0.
The cost of a path from s to t is the sum of the vertex weights of all vertices on the path, including s and t, plus the sum of the edge weights of the traversed edges.
For s == t, the cost is the vertex weight of s.
If no path from s to t exists, the answer for that query is None.
Return a list with one answer per query, in query order. Each answer is an integer or None.

Limits: n <= 2000, len(initial_edges) <= 6000, len(updates) <= 1500, len(queries) <= 1500, and all weights are integers from 0 to 1000.
The solution must handle the largest sizes in about a second.

Worked example:
dynamic_dijkstra_edge_weight_updates(
    3,
    [[0, 1, 2], [1, 2, 3], [0, 2, 10]],
    [["vertex", 1, 5], ["edge", 0, 1, 1]],
    [[0, 2], [2, 0]]
)
returns [9, None]
because the best path from 0 to 2 is 0 -> 1 -> 2 with cost 0 + 5 + 0 + 1 + 3 = 9, and there is no path from 2 to 0.
'''

ENTRY = "dynamic_dijkstra_edge_weight_updates"


def brute(n, initial_edges, updates, queries):
    vertex = [0] * n
    adj = [{} for _ in range(n)]

    for u, v, w in initial_edges:
        adj[u][v] = w

    for op in updates:
        if op[0] == "edge":
            _, u, v, w = op
            adj[u][v] = w
        elif op[0] == "vertex":
            _, v, w = op
            vertex[v] = w

    answers = []
    for s, t in queries:
        if s == t:
            answers.append(vertex[s])
            continue

        dist = [None] * n
        dist[s] = vertex[s]
        for _ in range(n - 1):
            changed = False
            for u in range(n):
                if dist[u] is None:
                    continue
                for v, w in adj[u].items():
                    cand = dist[u] + w + vertex[v]
                    if dist[v] is None or cand < dist[v]:
                        dist[v] = cand
                        changed = True
            if not changed:
                break
        answers.append(dist[t])

    return answers


def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [], [], [[0, 0]]),
        (2, [[0, 1, 5]], [], [[0, 1], [1, 0]]),
        (2, [[0, 1, 5]], [["vertex", 1, 10]], [[0, 1]]),
        (3, [[0, 1, 1], [1, 2, 1], [0, 2, 10]], [], [[0, 2]]),
        (2, [[0, 1, 5], [1, 0, 5]], [], [[0, 1], [1, 0]]),
        (2, [[0, 1, 0]], [["vertex", 0, 0], ["vertex", 1, 0]], [[0, 1]]),
        (2, [[0, 1, 1000]], [], [[0, 1]]),
        (2, [[0, 1, 1]], [["edge", 0, 1, 9]], [[0, 1]]),
        (2, [[0, 1, 9]], [["edge", 0, 1, 1]], [[0, 1]]),
        (3, [[0, 1, 1], [1, 2, 1]], [["vertex", 1, 7]], [[0, 2]]),
        (2, [], [["edge", 0, 1, 4]], [[0, 1]]),
        (2, [], [], [[0, 1], [1, 0]]),
        (1, [], [["vertex", 0, 3]], [[0, 0]]),
        (2, [[0, 1, 1], [1, 0, 1]], [], [[0, 1], [1, 0]]),
        (2, [[0, 1, 5]], [["vertex", 1, 0]], [[0, 1]]),
        (3, [[0, 2, 1000], [1, 2, 1000]], [], [[0, 2], [1, 2]]),
        (2, [[0, 1, 1]], [["edge", 0, 1, 2]], []),
        (2, [[0, 1, 1]], [], [[0, 1]]),
        (1, [[0, 0, 5]], [], [[0, 0]]),
        (1, [[0, 0, 5]], [["vertex", 0, 2]], [[0, 0]]),
        (2, [[0, 1, 1]], [["vertex", 0, 4]], [[0, 1]]),
        (2, [[0, 1, 1]], [["vertex", 1, 4]], [[0, 1]]),
        (3, [[0, 1, 2], [1, 2, 2], [0, 2, 100]], [["edge", 0, 2, 3]], [[0, 2]]),
        (4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 100]], [["vertex", 2, 8]], [[0, 3]]),
    ]

    while len(tuples) < 35:
        n = rng.randint(1, 5)
        edges = []
        edge_set = set()
        for _ in range(rng.randint(0, 6)):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            if (u, v) in edge_set:
                continue
            w = rng.randint(0, 20)
            edges.append([u, v, w])
            edge_set.add((u, v))

        updates = []
        for _ in range(rng.randint(0, 4)):
            if rng.random() < 0.5:
                v = rng.randint(0, n - 1)
                w = rng.randint(0, 20)
                updates.append(["vertex", v, w])
            else:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                w = rng.randint(0, 20)
                updates.append(["edge", u, v, w])

        queries = []
        for _ in range(rng.randint(0, 4)):
            s = rng.randint(0, n - 1)
            t = rng.randint(0, n - 1)
            queries.append([s, t])

        tuples.append((n, edges, updates, queries))

    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        edges = []
        edge_set = set()
        while len(edges) < 6000:
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            if (u, v) in edge_set:
                continue
            w = rng.randint(0, 1000)
            edges.append([u, v, w])
            edge_set.add((u, v))

        updates = []
        for _ in range(1500):
            if rng.random() < 0.5:
                v = rng.randint(0, n - 1)
                w = rng.randint(0, 1000)
                updates.append(["vertex", v, w])
            else:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                w = rng.randint(0, 1000)
                updates.append(["edge", u, v, w])

        queries = []
        for _ in range(1500):
            s = rng.randint(0, n - 1)
            t = rng.randint(0, n - 1)
            queries.append([s, t])

        tuples.append((n, edges, updates, queries))

    return tuples
