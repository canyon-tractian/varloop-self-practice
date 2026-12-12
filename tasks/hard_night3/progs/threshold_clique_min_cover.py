SPEC = '''
threshold_clique_min_cover(n, edges, weights, threshold)

Given an undirected graph on vertices 0..n-1, given as an edge list, vertex weights, and a numeric threshold, find a minimum-weight vertex cover of the subgraph formed by the maximal cliques whose total vertex weight strictly exceeds threshold.

Input guarantees:
- The graph is a disjoint union of cliques.
- Maximal cliques are exactly the connected components of the graph.
- The weight of a clique is the sum of the weights of its vertices.
- A clique exceeds the threshold when its weight is strictly greater than threshold.
- A vertex cover S covers every edge inside every selected clique: for every edge (u, v) inside a selected clique, at least one of u and v is in S.
- Return the sorted list of vertex indices in S.
- Among all minimum-weight covers, return the lexicographically smallest sorted list of vertex indices.

Input size limits:
- n up to 3000.
- Total edges up to 150000.
- Vertex weights are integers from 1 to 10^9.
- Threshold is an integer from 0 to 10^12.
- A correct solution must handle the largest inputs in about one second.

Worked example:
threshold_clique_min_cover(4, [[0, 1], [0, 2], [1, 2]], [5, 1, 1, 100], 6)
returns [1, 2].
The maximal cliques are {0, 1, 2} with weight 7 and {3} with weight 100. Both exceed 6. The clique {3} has no edges. For {0, 1, 2}, the minimum-weight cover excludes vertex 0 and covers vertices 1 and 2, so the answer is [1, 2].
'''

ENTRY = "threshold_clique_min_cover"

def brute(n, edges, weights, threshold):
    adjacency = [set() for _ in range(n)]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)

    visited = [False] * n
    cliques = []
    for start in range(n):
        if visited[start]:
            continue
        stack = [start]
        visited[start] = True
        comp = []
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adjacency[x]:
                if not visited[y]:
                    visited[y] = True
                    stack.append(y)
        cliques.append(sorted(comp))

    selected = [c for c in cliques if sum(weights[v] for v in c) > threshold]
    edge_set = set()
    for c in selected:
        for i in range(len(c)):
            for j in range(i + 1, len(c)):
                edge_set.add((c[i], c[j]))

    best = None
    best_key = None
    for mask in range(0, 1 << n):
        S = [i for i in range(n) if (mask >> i) & 1]
        S_set = set(S)
        ok = True
        for u, v in edge_set:
            if u not in S_set and v not in S_set:
                ok = False
                break
        if not ok:
            continue
        key = (sum(weights[i] for i in S), S)
        if best_key is None or key < best_key:
            best_key = key
            best = S
    return best if best is not None else []

def gen_small(rng):
    cases = [
        (0, [], [], 0),
        (1, [], [5], 10),
        (1, [], [5], 4),
        (2, [[0, 1]], [3, 7], 9),
        (2, [[0, 1]], [3, 7], 10),
        (3, [[0, 1], [0, 2], [1, 2]], [5, 5, 1], 9),
        (4, [[0, 1], [0, 2], [1, 2]], [1, 2, 3, 100], 5),
        (4, [[0, 1], [0, 2], [1, 2]], [1, 2, 3, 100], 6),
        (5, [[0, 1], [0, 2], [1, 2]], [10, 1, 1, 1, 1], 12),
        (5, [[0, 1], [0, 2], [1, 2]], [10, 1, 1, 1, 1], 11),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        weights = [rng.randint(1, 5) for _ in range(n)]
        edges = []
        i = 0
        while i < n:
            size = rng.randint(1, min(3, n - i))
            comp = list(range(i, i + size))
            for a in range(size):
                for b in range(a + 1, size):
                    edges.append([comp[a], comp[b]])
            i += size
        threshold = rng.randint(0, 15)
        cases.append((n, edges, weights, threshold))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        weights = [rng.randint(1, 1000) for _ in range(n)]
        edges = []
        i = 0
        while i < n:
            size = rng.randint(1, 12)
            if i + size > n:
                size = n - i
            comp = list(range(i, i + size))
            for a in range(size):
                for b in range(a + 1, size):
                    edges.append([comp[a], comp[b]])
            i += size
        cases.append((n, edges, weights, 1000))
    return cases
