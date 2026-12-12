SPEC = '''
count_zero_xor_edges_by_size_modulus(n, edges, labels, residue, mod)

You are given a tree on vertices 1..n. `edges` is a list of undirected edges `[u, v]`, and `labels` has the same length; `labels[i]` is the xor value of `edges[i]`. A subgraph is determined by a nonempty vertex set S and consists of all edges of the tree whose both endpoints lie in S. It is valid iff:
1. S induces a connected subgraph (equivalently, S is a subtree of the given tree);
2. every edge inside S has xor value 0;
3. |S| % mod == residue.

Return the number of valid subgraphs modulo 1_000_000_007.

Input limits: 1 <= n <= 200_000, 1 <= mod <= 64, 0 <= residue < mod, labels are nonnegative integers. The solution must handle the largest sizes in about one second.

Worked example:
count_zero_xor_edges_by_size_modulus(3, [[1, 2], [2, 3]], [0, 0], 2, 3)
returns 2, because the valid subtrees of size 2 are {1, 2} and {2, 3}.
'''

ENTRY = "count_zero_xor_edges_by_size_modulus"

def brute(n, edges, labels, residue, mod):
    MOD = 1_000_000_007
    edge_list = list(zip(edges, labels))

    def connected_and_zero(S):
        S_set = set(S)
        adj = {v: [] for v in S_set}
        for (u, v), lab in edge_list:
            if u in S_set and v in S_set:
                if lab != 0:
                    return False
                adj[u].append(v)
                adj[v].append(u)
        start = min(S_set)
        seen = {start}
        stack = [start]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        return len(seen) == len(S_set)

    count = 0
    for size in range(1, n + 1):
        if size % mod != residue % mod:
            continue
        for S in itertools.combinations(range(1, n + 1), size):
            if connected_and_zero(S):
                count += 1
    return count % MOD

def gen_small(rng):
    tuples = [
        (1, [], [], 0, 1),
        (1, [], [], 0, 2),
        (2, [[1, 2]], [0], 0, 2),
        (2, [[1, 2]], [1], 0, 2),
        (3, [[1, 2], [2, 3]], [0, 0], 2, 3),
        (3, [[1, 2], [2, 3]], [0, 1], 1, 2),
        (4, [[1, 2], [2, 3], [3, 4]], [0, 0, 0], 1, 3),
        (4, [[1, 2], [2, 3], [3, 4]], [0, 1, 0], 2, 2),
        (5, [[1, 2], [2, 3], [3, 4], [4, 5]], [0, 0, 0, 0], 0, 5),
        (5, [[1, 2], [2, 3], [3, 4], [4, 5]], [1, 0, 0, 0], 1, 4),
        (6, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], [0, 0, 0, 0, 0], 3, 6),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 9)
        edges = []
        labels = []
        for v in range(2, n + 1):
            u = rng.randint(1, v - 1)
            edges.append([u, v])
            labels.append(rng.choice([0, 0, 1]))
        mod = rng.randint(1, 5)
        residue = rng.randint(0, mod - 1)
        tuples.append((n, edges, labels, residue, mod))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200_000
        edges = []
        labels = []
        for v in range(2, n + 1):
            u = rng.randint(1, v - 1)
            edges.append([u, v])
            labels.append(0 if rng.random() < 0.5 else 1)
        mod = rng.choice([2, 7, 64])
        residue = rng.randint(0, mod - 1)
        tuples.append((n, edges, labels, residue, mod))
    return tuples
