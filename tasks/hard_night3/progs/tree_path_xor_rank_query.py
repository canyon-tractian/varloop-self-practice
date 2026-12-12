import bisect
from collections import deque

SPEC = '''
tree_path_xor_rank_query(n, edges, queries) -> list[int]

You are given a tree with n vertices numbered 0 through n-1. The list `edges` contains n-1 undirected edges as tuples `(u, v, w)`, where `u` and `v` are 0-based vertex indices and `w` is a nonnegative integer edge weight.

For every unordered pair of vertices `(i, j)` with `0 <= i <= j < n`, compute the path-XOR value: the XOR of the weights of the edges on the unique path between `i` and `j`. For `i == j`, the path-XOR value is 0.

For each query value `q` in `queries`, return how many path-XOR values are at most `q`. Return a list of integers, one per query, in the same order as `queries`.

Input size limits: `0 <= n <= 1200`, `edges` is exactly a tree on `n` vertices, `0 <= w < 2**20`, `0 <= len(queries) <= 100`, and query values are integers. The solution must handle the largest sizes in about a second.

Worked example:
`tree_path_xor_rank_query(3, [(0, 1, 5), (1, 2, 5)], [0, 5, 10])`
returns `[4, 6, 6]`.
The path-XOR values for pairs `i <= j` are `[0, 5, 0, 0, 5, 0]`, i.e. four `0`s and two `5`s. Thus the counts at most `0`, at most `5`, and at most `10` are `4`, `6`, and `6`.
'''

ENTRY = "tree_path_xor_rank_query"

def brute(n, edges, queries):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    def path_xor(s, t):
        if s == t:
            return 0
        parent = [-1] * n
        pw = [0] * n
        parent[s] = s
        pw[s] = 0
        dq = deque([s])
        while dq:
            u = dq.popleft()
            if u == t:
                break
            for v, w in adj[u]:
                if parent[v] == -1:
                    parent[v] = u
                    pw[v] = pw[u] ^ w
                    dq.append(v)
        return pw[t]

    values = []
    for i in range(n):
        for j in range(i, n):
            values.append(path_xor(i, j))
    values.sort()
    return [bisect.bisect_right(values, q) for q in queries]

def gen_small(rng):
    tuples = [
        (0, [], []),
        (0, [], [0, 5]),
        (1, [], []),
        (1, [], [0]),
        (1, [], [-1, 0, 10]),
        (2, [(0, 1, 0)], [0]),
        (2, [(0, 1, 7)], [-1, 0, 7, 8]),
        (2, [(0, 1, 2**20 - 1)], [2**20 - 1, 2**20]),
        (3, [(0, 1, 5), (1, 2, 5)], [0, 5, 10]),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 3)], [0, 1, 2, 3, 4, 5, 6]),
        (4, [(0, 1, 9), (0, 2, 9), (0, 3, 9)], [0, 9, 18]),
        (5, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 4, 4)], [0, 4, 8, 12]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 6)
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(1, n):
            v = perm[i]
            u = perm[rng.randrange(i)]
            w = rng.randrange(0, 16)
            edges.append((u, v, w))
        queries = [rng.randrange(-2, 20) for _ in range(rng.randint(0, 5))]
        tuples.append((n, edges, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1200
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(1, n):
            v = perm[i]
            u = perm[rng.randrange(i)]
            w = rng.randrange(0, 2**20)
            edges.append((u, v, w))
        queries = [rng.randrange(-1, 2**20 + 1) for _ in range(100)]
        tuples.append((n, edges, queries))
    return tuples
