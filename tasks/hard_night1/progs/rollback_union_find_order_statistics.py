import random

SPEC = '''
rollback_union_find_order_statistics(n, initial_edges, colors, queries)

You are given an undirected graph on vertices 0..n-1. The initial graph is given by initial_edges, a list of distinct undirected edges [u, v]; it forms a forest, so len(initial_edges) <= max(0, n - 1). Each vertex i has a color colors[i], an integer with 0 <= colors[i] < 2^20.

Queries are processed online in order. Each query is a list:
- ["add", u, v]: insert the undirected edge u-v. If u == v, or the edge is already present, do nothing.
- ["del", u, v]: delete the undirected edge u-v. If u == v, or the edge is absent, do nothing.
- ["kth", k]: compute the color-xor of every connected component, where the color-xor of a component is the bitwise XOR of colors[i] over all vertices i in that component. Return the kth smallest color-xor value among components, using 1-based k. If k < 1 or k is larger than the number of components, return -1.

The function returns a list of integers: the answers to all ["kth", k] queries, in query order. Edge insertion/deletion queries produce no output.

Input limits: 0 <= n <= 150000; len(colors) == n; len(initial_edges) <= max(0, n - 1); len(queries) <= 150000; 0 <= colors[i] < 2^20; u, v are in [0, n - 1]; k is an integer. The solution must handle the largest sizes in about a second.

Worked example:
n = 3
initial_edges = [[0, 1]]
colors = [1, 2, 4]
queries = [
    ["kth", 1],
    ["add", 1, 2],
    ["kth", 1],
    ["kth", 2],
    ["del", 0, 1],
    ["kth", 1],
    ["kth", 2],
    ["kth", 3]
]
Answer: [3, 7, -1, 1, 6, -1]
'''

ENTRY = "rollback_union_find_order_statistics"

def brute(n, initial_edges, colors, queries):
    adj = [[] for _ in range(n)]
    edge_set = set()

    def key(u, v):
        return (u, v) if u < v else (v, u)

    for e in initial_edges:
        u, v = e
        if u == v:
            continue
        k = key(u, v)
        if k not in edge_set:
            edge_set.add(k)
            adj[u].append(v)
            adj[v].append(u)

    answers = []
    for q in queries:
        if q[0] == "add":
            u, v = q[1], q[2]
            if u == v:
                continue
            k = key(u, v)
            if k not in edge_set:
                edge_set.add(k)
                adj[u].append(v)
                adj[v].append(u)
        elif q[0] == "del":
            u, v = q[1], q[2]
            if u == v:
                continue
            k = key(u, v)
            if k in edge_set:
                edge_set.remove(k)
                adj[u].remove(v)
                adj[v].remove(u)
        elif q[0] == "kth":
            k = q[1]
            seen = [False] * n
            vals = []
            for s in range(n):
                if seen[s]:
                    continue
                stack = [s]
                seen[s] = True
                x = 0
                while stack:
                    u = stack.pop()
                    x ^= colors[u]
                    for v in adj[u]:
                        if not seen[v]:
                            seen[v] = True
                            stack.append(v)
                vals.append(x)
            vals.sort()
            if k < 1 or k > len(vals):
                answers.append(-1)
            else:
                answers.append(vals[k - 1])
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [], [0], [["kth", 1]]),
        (1, [], [7], [["kth", 0], ["kth", 1], ["kth", 2]]),
        (2, [], [5, 3], [["kth", 1], ["kth", 2], ["kth", 3]]),
        (2, [[0, 1]], [5, 3], [["kth", 1], ["kth", 2]]),
        (2, [[0, 1]], [5, 3], [["add", 0, 1], ["kth", 1]]),
        (2, [], [5, 3], [["del", 0, 1], ["kth", 1], ["kth", 2]]),
        (3, [[0, 1]], [1, 2, 4], [["kth", 1], ["add", 1, 2], ["kth", 1], ["kth", 2], ["del", 0, 1], ["kth", 1], ["kth", 2], ["kth", 3]]),
        (3, [[0, 1], [1, 2]], [1, 2, 4], [["kth", 1]]),
        (3, [[0, 1], [1, 2]], [1, 2, 4], [["del", 1, 2], ["kth", 1], ["kth", 2], ["kth", 3]]),
        (4, [[0, 1], [2, 3]], [1, 2, 3, 4], [["kth", 1], ["kth", 2], ["kth", 3]]),
        (4, [[0, 1], [2, 3]], [1, 2, 3, 4], [["add", 1, 2], ["kth", 1], ["kth", 2]]),
        (3, [[0, 1], [0, 2]], [2, 2, 5], [["kth", 1]]),
        (3, [[0, 1], [0, 2]], [2, 2, 5], [["del", 0, 1], ["del", 0, 2], ["kth", 1], ["kth", 2], ["kth", 3]]),
        (2, [[0, 1]], [0, 0], [["kth", 1]]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 1, 1, 1, 1], [["kth", 1]]),
        (2, [], [9, 9], [["add", 0, 1], ["kth", 1]]),
        (2, [[0, 1]], [9, 9], [["del", 0, 1], ["kth", 1], ["kth", 2]]),
        (1, [], [0], [["add", 0, 0], ["kth", 1]]),
        (2, [], [1, 2], [["add", 0, 0], ["kth", 1], ["kth", 2]]),
        (3, [[0, 1]], [4, 4, 4], [["kth", 1], ["kth", 2], ["kth", 3]]),
        (4, [[0, 1], [2, 3]], [7, 7, 7, 7], [["add", 1, 2], ["kth", 1], ["kth", 2]]),
        (3, [], [6, 3, 5], [["add", 0, 1], ["add", 1, 2], ["kth", 1]]),
        (4, [[0, 1], [1, 2]], [1, 2, 3, 4], [["del", 1, 2], ["kth", 1], ["kth", 2], ["kth", 3], ["kth", 4]]),
        (2, [[0, 1]], [2, 8], [["kth", 1], ["del", 0, 1], ["kth", 1], ["kth", 2]]),
    ]

    while len(cases) < 28:
        n = rng.randint(0, 6)
        possible = [(i, j) for i in range(n) for j in range(i + 1, n)]
        rng.shuffle(possible)
        m = rng.randint(0, max(0, n - 1))
        initial = [list(e) for e in possible[:m]]
        colors = [rng.randint(0, 7) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 8)):
            t = rng.random()
            if t < 0.35 and n >= 2:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                if u == v:
                    continue
                queries.append(["add", u, v])
            elif t < 0.65 and n >= 2:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
                if u == v:
                    continue
                queries.append(["del", u, v])
            else:
                queries.append(["kth", rng.randint(-1, n + 1)])
        cases.append((n, initial, colors, queries))
    return cases

def gen_large(rng):
    cases = []
    n = 150000
    for _ in range(3):
        initial = []
        for i in range(1, n):
            p = rng.randrange(i)
            initial.append([p, i])
        colors = [rng.randrange(1 << 20) for _ in range(n)]
        queries = []
        for _ in range(150000):
            t = rng.random()
            if t < 0.38:
                u = rng.randrange(n)
                v = rng.randrange(n)
                if u == v:
                    continue
                queries.append(["add", u, v])
            elif t < 0.68:
                u = rng.randrange(n)
                v = rng.randrange(n)
                if u == v:
                    continue
                queries.append(["del", u, v])
            else:
                queries.append(["kth", rng.randint(1, n)])
        cases.append((n, initial, colors, queries))
    return cases
