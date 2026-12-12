import random

SPEC = '''
offline_dynamic_connectivity_xor_labels(n, ops, queries)

You are given a forest of n labeled nodes, initially with no edges.
Operations are applied in the order given:
  ('insert', u, v, w): add an edge between u and v with xor label w.
      Guaranteed to connect two different components, so the graph remains a forest.
  ('delete', u, v): remove an existing edge between u and v.

Queries are tuples (t, u, v, x). After exactly t operations have been applied,
determine whether u and v are connected and the xor of the labels on the path
between u and v equals x.

Return a list of booleans, one for each query, in query order.

Rules:
  - Node labels are integers from 1 to n.
  - w is an integer from 0 to 2^20 - 1.
  - t is an integer from 0 to len(ops).
  - For u == v, the path xor is 0.
  - If u and v are disconnected, the answer is False.
  - Input limits: n, len(ops), and len(queries) are each at most 200000.
    A solution must handle the largest inputs in about one second.

Worked example:
  n = 3
  ops = [('insert', 1, 2, 1), ('insert', 2, 3, 2), ('delete', 2, 3)]
  queries = [(2, 1, 3, 3), (3, 1, 3, 3), (1, 1, 3, 3)]
  Expected return: [True, False, False]
  Explanation: after two inserts the path 1-2-3 has xor 1 ^ 2 = 3.
  After the delete, 1 and 3 are disconnected. After one insert, 1 and 3 are disconnected.
'''

ENTRY = "offline_dynamic_connectivity_xor_labels"


def brute(n, ops, queries):
    def apply_ops(ops, t):
        adj = {i: [] for i in range(1, n + 1)}
        for op in ops[:t]:
            if op[0] == 'insert':
                _, u, v, w = op
                adj[u].append((v, w))
                adj[v].append((u, w))
            elif op[0] == 'delete':
                _, u, v = op
                adj[u] = [(x, w) for x, w in adj[u] if x != v]
                adj[v] = [(x, w) for x, w in adj[v] if x != u]
        return adj

    def path_xor(adj, u, v):
        if u == v:
            return 0
        seen = {u}
        stack = [(u, 0)]
        while stack:
            x, acc = stack.pop()
            for y, w in adj[x]:
                if y in seen:
                    continue
                acc2 = acc ^ w
                if y == v:
                    return acc2
                seen.add(y)
                stack.append((y, acc2))
        return None

    answers = []
    for t, u, v, x in queries:
        adj = apply_ops(ops, t)
        got = path_xor(adj, u, v)
        answers.append(got is not None and got == x)
    return answers


def gen_small(rng):
    def uf_make(n):
        parent = list(range(n + 1))
        rank = [0] * (n + 1)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1
            return True

        return find, union

    cases = [
        (1, [], [(0, 1, 1, 0)]),
        (1, [], [(0, 1, 1, 1)]),
        (2, [], [(0, 1, 2, 5)]),
        (2, [('insert', 1, 2, 3)], [(1, 1, 2, 3), (1, 1, 2, 4), (0, 1, 2, 3)]),
        (2, [('insert', 1, 2, 3), ('delete', 1, 2)], [(1, 1, 2, 3), (2, 1, 2, 3)]),
        (3, [('insert', 1, 2, 1), ('insert', 2, 3, 2)], [(2, 1, 3, 3), (2, 1, 3, 1), (2, 1, 3, 0)]),
        (3, [('insert', 1, 2, 1), ('insert', 2, 3, 1)], [(2, 1, 3, 0)]),
        (3, [('insert', 1, 2, 5), ('insert', 2, 3, 7), ('delete', 2, 3)], [(2, 1, 3, 2), (3, 1, 3, 2)]),
        (4, [('insert', 1, 2, 1), ('insert', 2, 3, 2), ('insert', 3, 4, 4)], [(3, 1, 4, 7), (3, 1, 4, 6), (1, 1, 4, 7)]),
        (4, [('insert', 1, 2, 9), ('insert', 3, 4, 9)], [(2, 1, 3, 0), (2, 1, 2, 9), (2, 3, 4, 9)]),
        (5, [('insert', 1, 2, 1), ('insert', 2, 3, 1), ('insert', 3, 4, 1), ('insert', 4, 5, 1)], [(4, 1, 5, 0), (4, 1, 5, 1)]),
        (3, [('insert', 1, 2, 0), ('insert', 2, 3, 0)], [(2, 1, 3, 0)]),
        (6, [('insert', 1, 2, 3), ('insert', 2, 3, 5), ('insert', 4, 5, 7), ('insert', 5, 6, 11)], [(4, 1, 3, 6), (4, 4, 6, 12), (4, 1, 6, 6)]),
        (5, [('insert', 1, 2, 2), ('insert', 2, 3, 2), ('insert', 3, 4, 2), ('insert', 4, 5, 2)], [(4, 1, 5, 0), (4, 1, 5, 2)]),
        (4, [('insert', 1, 2, 1), ('insert', 2, 3, 1), ('insert', 3, 4, 1)], [(3, 1, 4, 1), (3, 1, 4, 3), (3, 2, 3, 1)]),
        (7, [('insert', 1, 2, 1), ('insert', 2, 3, 2), ('insert', 3, 4, 4), ('insert', 4, 5, 8), ('insert', 5, 6, 16), ('insert', 6, 7, 32)], [(6, 1, 7, 63), (6, 1, 7, 62)]),
        (4, [('insert', 1, 2, 1), ('insert', 2, 3, 2), ('delete', 1, 2), ('insert', 1, 4, 4)], [(3, 1, 3, 3), (4, 1, 3, 7), (4, 1, 4, 4)]),
        (5, [('insert', 1, 2, 1), ('insert', 2, 3, 1), ('insert', 3, 4, 1), ('insert', 4, 5, 1), ('delete', 2, 3)], [(5, 1, 4, 0), (5, 1, 4, 1), (4, 1, 4, 1)]),
        (3, [('insert', 1, 2, 1), ('insert', 2, 3, 1)], [(2, 1, 3, 0), (2, 1, 3, 0), (2, 3, 1, 0)]),
        (8, [('insert', 1, 2, 1), ('insert', 2, 3, 2), ('insert', 3, 4, 4), ('insert', 4, 5, 8), ('insert', 5, 6, 16), ('insert', 6, 7, 32), ('insert', 7, 8, 64)], [(7, 1, 8, 127), (7, 1, 8, 126)]),
        (4, [('insert', 1, 2, 15), ('insert', 2, 3, 15), ('insert', 3, 4, 15)], [(3, 1, 4, 15), (3, 1, 4, 0)]),
        (6, [('insert', 1, 2, 1), ('insert', 3, 4, 2), ('insert', 5, 6, 4)], [(3, 1, 4, 3), (3, 1, 2, 1), (3, 5, 6, 4)]),
        (5, [('insert', 1, 2, 1), ('insert', 2, 3, 2), ('insert', 3, 4, 3), ('insert', 4, 5, 4)], [(4, 1, 5, 10), (4, 1, 5, 9)]),
        (2, [('insert', 1, 2, 0)], [(1, 1, 2, 0), (1, 1, 2, 1)]),
        (9, [('insert', 1, 2, 1), ('insert', 2, 3, 1), ('insert', 3, 4, 1), ('insert', 4, 5, 1), ('insert', 5, 6, 1), ('insert', 6, 7, 1), ('insert', 7, 8, 1), ('insert', 8, 9, 1)], [(8, 1, 9, 0), (8, 1, 9, 1)]),
    ]

    while len(cases) < 25:
        n = rng.randint(1, 6)
        find, union = uf_make(n)
        ops = []
        edges = []
        for _ in range(rng.randint(0, 8)):
            if not edges or rng.random() < 0.55:
                u = rng.randint(1, n)
                v = rng.randint(1, n)
                if u == v:
                    continue
                if find(u) == find(v):
                    continue
                w = rng.randint(0, 7)
                if union(u, v):
                    ops.append(('insert', u, v, w))
                    edges.append((u, v))
            else:
                idx = rng.randrange(len(edges))
                u, v = edges.pop(idx)
                ops.append(('delete', u, v))
        queries = []
        for _ in range(rng.randint(1, 5)):
            t = rng.randint(0, len(ops))
            u = rng.randint(1, n)
            v = rng.randint(1, n)
            x = rng.randint(0, 7)
            queries.append((t, u, v, x))
        cases.append((n, ops, queries))

    return cases[:25]


def gen_large(rng):
    def uf_make(n):
        parent = list(range(n + 1))
        rank = [0] * (n + 1)

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            ra, rb = find(a), find(b)
            if ra == rb:
                return False
            if rank[ra] < rank[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            if rank[ra] == rank[rb]:
                rank[ra] += 1
            return True

        return find, union

    results = []
    for _ in range(3):
        n = 160000
        find, union = uf_make(n)
        ops = []
        edges = []
        for _ in range(n - 1):
            while True:
                u = rng.randint(1, n)
                v = rng.randint(1, n)
                if u != v and find(u) != find(v):
                    break
            w = rng.randint(0, (1 << 20) - 1)
            union(u, v)
            ops.append(('insert', u, v, w))
            edges.append((u, v))
        for _ in range(170000 - (n - 1)):
            u = rng.randint(1, n)
            v = rng.randint(1, n)
            if u != v and find(u) != find(v):
                w = rng.randint(0, (1 << 20) - 1)
                union(u, v)
                ops.append(('insert', u, v, w))
                edges.append((u, v))
            elif edges:
                idx = rng.randrange(len(edges))
                a, b = edges.pop(idx)
                ops.append(('delete', a, b))
        queries = []
        for _ in range(170000):
            t = rng.randint(0, len(ops))
            u = rng.randint(1, n)
            v = rng.randint(1, n)
            x = rng.randint(0, (1 << 20) - 1)
            queries.append((t, u, v, x))
        results.append((n, ops, queries))
    return results
