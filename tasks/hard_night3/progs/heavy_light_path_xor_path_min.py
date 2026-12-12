SPEC = '''heavy_light_path_xor_path_min(n, edges, queries)

You are given a tree with n nodes numbered 1..n. The edges list has n-1 undirected edges, each a tuple (u, v, w), where w is a nonnegative integer weight. The tree is rooted at node 1.

For any two nodes u and v, define path_xor(u, v) as the XOR of the weights of the edges on the unique path between u and v.

Queries are processed in order. Each query is one of:
- ("update", i, w): set the weight of edge i (0-based) to w. Updates produce no answer.
- ("query", u, v): answer path_xor(u, v).
- ("min_query", u, S): answer min(path_xor(u, s) for s in S). S is nonempty.

Return a list of integer answers for all query and min_query queries, in the order they appear.

Input limits: 1 <= n <= 100000, len(edges) = n - 1, 0 <= w < 2^30, len(queries) <= 100000, and every S has size at most 30. The largest tests must be handled in about one second.

Worked example:
n = 4
edges = [(1, 2, 1), (2, 3, 2), (3, 4, 3)]
queries = [("query", 1, 4), ("update", 1, 6), ("query", 1, 4), ("min_query", 1, [1, 2, 3, 4])]
Answers: [0, 4, 0]
Reason: initially path 1-2-3-4 has xor 1 xor 2 xor 3 = 0. After setting edge 1 to 6, the path xor is 1 xor 6 xor 3 = 4. After the update, path_xor(1, 1) = 0, path_xor(1, 2) = 1, path_xor(1, 3) = 7, path_xor(1, 4) = 4, so the minimum is 0.
'''

ENTRY = "heavy_light_path_xor_path_min"


def brute(n, edges, queries):
    adj = [[] for _ in range(n + 1)]
    weights = [w for _, _, w in edges]
    for i, (u, v, w) in enumerate(edges):
        adj[u].append((v, i))
        adj[v].append((u, i))

    def path_xor(u, v):
        if u == v:
            return 0
        parent = [-1] * (n + 1)
        pe = [-1] * (n + 1)
        seen = [False] * (n + 1)
        seen[u] = True
        stack = [u]
        while stack:
            x = stack.pop()
            if x == v:
                break
            for y, i in adj[x]:
                if not seen[y]:
                    seen[y] = True
                    parent[y] = x
                    pe[y] = i
                    stack.append(y)
        val = 0
        x = v
        while x != u:
            val ^= weights[pe[x]]
            x = parent[x]
        return val

    answers = []
    for q in queries:
        op = q[0]
        if op == "update":
            i, w = q[1], q[2]
            weights[i] = w
        elif op == "query":
            u, v = q[1], q[2]
            answers.append(path_xor(u, v))
        elif op == "min_query":
            u, S = q[1], q[2]
            answers.append(min(path_xor(u, s) for s in S))
        else:
            raise ValueError("unknown query")
    return answers


def gen_small(rng):
    cases = [
        (1, [], [("query", 1, 1), ("min_query", 1, [1])]),
        (2, [(1, 2, 5)], [("query", 1, 2), ("update", 0, 3), ("query", 1, 2), ("min_query", 1, [1, 2])]),
        (3, [(1, 2, 7), (2, 3, 7)], [("query", 1, 3), ("update", 0, 7), ("query", 1, 3), ("min_query", 1, [1, 2, 3])]),
        (4, [(1, 2, 0), (2, 3, 0), (3, 4, 0)], [("query", 1, 4), ("min_query", 1, [1, 2, 3, 4])]),
        (5, [(1, 2, 1), (1, 3, 2), (2, 4, 4), (3, 5, 8)], [("query", 4, 5), ("update", 1, 0), ("query", 4, 5), ("min_query", 4, [2, 3, 4, 5])]),
    ]
    while len(cases) < 30:
        n = rng.randint(2, 8)
        edges = []
        for i in range(2, n + 1):
            p = rng.randint(1, i - 1)
            edges.append((p, i, rng.randint(0, 15)))
        queries = []
        for _ in range(rng.randint(1, 15)):
            r = rng.random()
            if r < 0.25:
                queries.append(("update", rng.randrange(len(edges)), rng.randint(0, 15)))
            elif r < 0.75:
                queries.append(("query", rng.randint(1, n), rng.randint(1, n)))
            else:
                S = rng.sample(range(1, n + 1), rng.randint(1, min(4, n)))
                queries.append(("min_query", rng.randint(1, n), S))
        cases.append((n, edges, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        edges = []
        for i in range(2, n + 1):
            p = rng.randint(1, i - 1)
            edges.append((p, i, rng.randint(0, (1 << 30) - 1)))
        queries = []
        for _ in range(100000):
            r = rng.random()
            if r < 0.30:
                queries.append(("update", rng.randrange(len(edges)), rng.randint(0, (1 << 30) - 1)))
            elif r < 0.80:
                queries.append(("query", rng.randint(1, n), rng.randint(1, n)))
            else:
                S = rng.sample(range(1, n + 1), rng.randint(1, 30))
                queries.append(("min_query", rng.randint(1, n), S))
        cases.append((n, edges, queries))
    return cases
