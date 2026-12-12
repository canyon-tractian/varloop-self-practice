SPEC = '''
count_paths_avoiding_transitive_triples(n, edges, order)

Count simple directed paths in a directed graph that do NOT contain three consecutive vertices forming a transitive triple.

Input:
- n: number of vertices, labeled 0..n-1.
- edges: list of directed edges (u, v), with 0 <= u, v < n. Each edge appears at most once. Self-loops are allowed but cannot be used twice in a simple path.
- order: list of all n vertices, a permutation of 0..n-1, giving the increasing order used for "a < b < c".

A transitive triple is a triple (a, b, c) of distinct vertices such that:
- a comes before b comes before c in order, and
- edges (a, b), (b, c), and (a, c) all exist.

A path is a sequence of vertices with no repeated vertex and with a directed edge between consecutive vertices. Count every simple directed path of length at least 1 (one vertex counts as a path) that has no consecutive triple (a, b, c) which is a transitive triple.

Return:
- an integer: the number of valid simple directed paths.

Limits:
- 0 <= n <= 200.
- edges may be as dense as a complete tournament, about n*(n-1)/2 edges, or up to n*(n-1) directed edges if both directions are allowed.
- order is a permutation of 0..n-1.
- The solution must handle the largest inputs in about one second.

Worked example:
count_paths_avoiding_transitive_triples(3, [(0, 1), (1, 2), (0, 2)], [0, 1, 2])
returns 6.

The simple paths are: [0], [1], [2], [0, 1], [1, 2], [0, 2], [0, 1, 2].
The triple (0, 1, 2) is transitive, so [0, 1, 2] is invalid. The other 6 paths are valid.
'''

ENTRY = "count_paths_avoiding_transitive_triples"

def brute(n, edges, order):
    adj = [[] for _ in range(n)]
    edge_set = set()
    for e in edges:
        u, v = e
        edge_set.add((u, v))
        adj[u].append(v)

    pos = {v: i for i, v in enumerate(order)}

    def is_transitive_triple(a, b, c):
        return (
            pos[a] < pos[b] < pos[c]
            and (a, b) in edge_set
            and (b, c) in edge_set
            and (a, c) in edge_set
        )

    def valid(path):
        for i in range(len(path) - 2):
            if is_transitive_triple(path[i], path[i + 1], path[i + 2]):
                return False
        return True

    count = 0

    def dfs(path):
        nonlocal count
        if valid(path):
            count += 1
        last = path[-1]
        for v in adj[last]:
            if v not in path:
                dfs(path + [v])

    for start in range(n):
        dfs([start])
    return count

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [0]),
        (1, [(0, 0)], [0]),
        (2, [], [0, 1]),
        (2, [(0, 1)], [0, 1]),
        (2, [(0, 1), (1, 0)], [0, 1]),
        (3, [(0, 1), (1, 2), (0, 2)], [0, 1, 2]),
        (3, [(0, 1), (1, 2)], [0, 1, 2]),
        (3, [(0, 1), (1, 2), (2, 0)], [0, 1, 2]),
        (3, [(0, 1), (1, 2), (2, 0), (0, 2)], [0, 1, 2]),
        (4, [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3), (0, 3)], [0, 1, 2, 3]),
        (4, [(0, 1), (1, 0), (2, 3), (3, 2)], [0, 1, 2, 3]),
        (4, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 2)], [0, 1, 2, 3]),
        (4, [(0, 2), (1, 3), (0, 3), (1, 2)], [0, 1, 2, 3]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (1, 3), (2, 4), (0, 3), (1, 4), (0, 4)], [0, 1, 2, 3, 4]),
    ]
    for _ in range(25):
        n = rng.randint(0, 5)
        possible = [(u, v) for u in range(n) for v in range(n)]
        edges = [e for e in possible if rng.random() < 0.25]
        order = list(range(n))
        rng.shuffle(order)
        cases.append((n, edges, order))
    return cases[:40]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 180
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.5:
                    edges.append((i, j))
                else:
                    edges.append((j, i))
        order = list(range(n))
        cases.append((n, edges, order))
    return cases
