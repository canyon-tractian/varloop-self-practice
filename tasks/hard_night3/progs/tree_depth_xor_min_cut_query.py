import itertools

SPEC = '''
tree_depth_xor_min_cut_query(n, parent, edge_xor, queries)

Rooted tree at node 0. parent[0] = -1 and for i > 0, 0 <= parent[i] < i.
edge_xor has length n; edge_xor[0] is unused and edge_xor[i] is the XOR label
of the edge between parent[i] and i. The path XOR of node v is the XOR of
edge_xor[j] for j on the path from 0 to v.

For each query threshold t (a positive integer), find the minimum number of
edges whose removal makes every node v with path_xor[v] >= t unreachable from
node 0. Return a list of integers, one per query, in the same order.

Limits: 1 <= n <= 2000, 1 <= len(queries) <= 2000, edge_xor values and
thresholds are integers in [0, 2**30 - 1], and thresholds are positive.
The solution must handle the largest sizes in about a second.

Worked example:
n = 3
parent = [-1, 0, 0]
edge_xor = [0, 5, 5]
queries = [5, 6]
path_xor = [0, 5, 5]
For t = 5, nodes 1 and 2 qualify and both edges must be cut, so the answer is 2.
For t = 6, no node qualifies, so the answer is 0.
Return [2, 0].
'''

ENTRY = "tree_depth_xor_min_cut_query"


def brute(n, parent, edge_xor, queries):
    edges = [(parent[i], i, edge_xor[i]) for i in range(1, n)]
    path = [0] * n
    for i in range(1, n):
        path[i] = path[parent[i]] ^ edge_xor[i]

    answers = []
    for t in queries:
        best = None
        for size in range(0, len(edges) + 1):
            found = False
            for combo in itertools.combinations(range(len(edges)), size):
                removed = set(combo)
                adj = [[] for _ in range(n)]
                for idx, (u, v, _w) in enumerate(edges):
                    if idx in removed:
                        continue
                    adj[u].append(v)
                    adj[v].append(u)
                reachable = [False] * n
                reachable[0] = True
                stack = [0]
                while stack:
                    u = stack.pop()
                    for v in adj[u]:
                        if not reachable[v]:
                            reachable[v] = True
                            stack.append(v)
                ok = True
                for v in range(n):
                    if path[v] >= t and reachable[v]:
                        ok = False
                        break
                if ok:
                    best = size
                    found = True
                    break
            if found:
                break
        answers.append(best)
    return answers


def gen_small(rng):
    cases = [
        (1, [-1], [0], [1]),
        (2, [-1, 0], [0, 5], [1, 5, 6]),
        (3, [-1, 0, 0], [0, 5, 5], [5, 6]),
        (3, [-1, 0, 1], [0, 3, 3], [3, 4]),
        (4, [-1, 0, 1, 1], [0, 1, 2, 3], [1, 2, 4]),
        (4, [-1, 0, 2, 2], [0, 7, 7, 0], [7, 8]),
        (5, [-1, 0, 0, 2, 2], [0, 4, 4, 4, 4], [4, 5]),
        (5, [-1, 0, 1, 1, 2], [0, 0, 0, 0, 0], [1, 2]),
        (6, [-1, 0, 0, 0, 0, 0], [0, 1, 2, 3, 4, 5], [1, 6]),
        (6, [-1, 0, 1, 2, 3, 4], [0, 1, 2, 3, 4, 5], [3, 6]),
        (7, [-1, 0, 0, 1, 1, 2, 2], [0, 6, 6, 6, 6, 6, 6], [6, 7]),
        (7, [-1, 0, 1, 2, 3, 4, 5], [0, 1, 1, 1, 1, 1, 1], [1, 2]),
    ]
    for _ in range(25):
        n = rng.randint(1, 7)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randint(0, i - 1))
        edge_xor = [0] + [rng.randint(0, 7) for _ in range(n - 1)]
        queries = [rng.randint(1, 8) for _ in range(rng.randint(1, 3))]
        cases.append((n, parent, edge_xor, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randint(0, i - 1))
        edge_xor = [0] + [rng.randint(0, 2**30 - 1) for _ in range(n - 1)]
        queries = [rng.randint(1, 2**30 - 1) for _ in range(2000)]
        cases.append((n, parent, edge_xor, queries))
    return cases
