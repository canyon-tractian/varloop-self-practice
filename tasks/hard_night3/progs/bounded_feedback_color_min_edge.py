from itertools import product

SPEC = '''
bounded_feedback_color_min_edge(n, edges, initial_colors, pattern, k)

You are given a directed simple graph on vertices 0..n-1. edges is a list of directed arcs (u, v) with u != v and no duplicate arcs. initial_colors has the same length as edges and gives each edge its current color. Colors are integers 0..k-1. pattern is a nonempty list of colors, length at most 3.

A cycle is a simple directed cycle: a nonempty closed directed walk with no repeated vertex. An edge-coloring makes a cycle satisfy pattern when the colors of the cycle's edges contain pattern as a subsequence, in the order traversed around the cycle.

We may recolor any subset of edges. The cost is the number of edges whose final color differs from initial_colors. Other edges may keep their initial colors.

Return the minimum cost over all colorings of all edges with colors 0..k-1 such that every simple directed cycle satisfies pattern. Return -1 if no such coloring exists.

Limits: n <= 120, len(edges) <= 240, k <= 3, len(pattern) <= 3. The solution must handle the largest sizes in about one second.

Worked example:
n = 3
edges = [(0, 1), (1, 2), (2, 0)]
initial_colors = [0, 0, 0]
pattern = [0, 1]
k = 2

Return 1. Recoloring any one edge to color 1 makes the cycle colors 0, 0, 1 up to rotation, which contains subsequence [0, 1]. Zero recolors cannot work because every edge is color 0.
'''

ENTRY = "bounded_feedback_color_min_edge"


def brute(n, edges, initial_colors, pattern, k):
    m = len(edges)
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges):
        adj[u].append((v, i))

    def contains_pattern(colors, pat):
        it = iter(colors)
        for p in pat:
            found = False
            for c in it:
                if c == p:
                    found = True
                    break
            if not found:
                return False
        return True

    def cycles_ok(colors):
        visited = [False] * n
        path = []

        def dfs(u, start):
            for v, i in adj[u]:
                if v == start:
                    cyc = [colors[j] for j in path] + [colors[i]]
                    if not contains_pattern(cyc, pattern):
                        return False
                elif not visited[v]:
                    visited[v] = True
                    path.append(i)
                    if not dfs(v, start):
                        return False
                    path.pop()
                    visited[v] = False
            return True

        for s in range(n):
            visited[s] = True
            path.clear()
            if not dfs(s, s):
                return False
            visited[s] = False
        return True

    best = None
    for assignment in product(range(k), repeat=m):
        cost = 0
        for a, b in zip(initial_colors, assignment):
            if a != b:
                cost += 1
        if best is not None and cost >= best:
            continue
        if cycles_ok(assignment):
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        (1, [], [], [0], 2),
        (2, [], [], [1], 2),
        (2, [(0, 1)], [0], [0], 2),
        (2, [(0, 1), (1, 0)], [0, 0], [0], 2),
        (2, [(0, 1), (1, 0)], [1, 1], [0], 2),
        (2, [(0, 1), (1, 0)], [0, 1], [0, 1], 2),
        (2, [(0, 1), (1, 0)], [0, 1], [1, 0], 2),
        (3, [(0, 1), (1, 2), (2, 0)], [0, 0, 0], [0, 1], 2),
        (3, [(0, 1), (1, 2), (2, 0)], [0, 0, 0], [1, 0], 2),
        (3, [(0, 1), (1, 2), (2, 0)], [0, 1, 0], [0, 1], 2),
        (2, [(0, 1), (1, 0)], [0, 0], [0], 1),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [0, 0, 0, 0], [0, 1], 2),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [0, 0, 0, 0], [1, 0], 2),
        (3, [(0, 1), (1, 0), (1, 2)], [0, 0, 0], [0], 2),
        (3, [(0, 1), (1, 0), (1, 2)], [1, 1, 0], [0], 2),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], [0, 0, 0, 0, 0], [0, 1, 0], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        possible = [(i, j) for i in range(n) for j in range(n) if i != j]
        rng.shuffle(possible)
        m = rng.randint(0, min(6, len(possible)))
        edges = possible[:m]
        k = rng.randint(2, 3)
        pattern = [rng.randint(0, k - 1) for _ in range(rng.randint(1, 2))]
        initial = [rng.randint(0, k - 1) for _ in edges]
        cases.append((n, edges, initial, pattern, k))
    return cases


def gen_large(rng):
    cases = []
    for idx in range(3):
        n = 120
        c = 30
        cycle_edges = [(i, (i + 1) % c) for i in range(c)]
        possible = [(v, r) for v in range(c, n) for r in range(c)]
        rng.shuffle(possible)
        extra = possible[:240 - c]
        edges = cycle_edges + extra
        k = 3
        pattern_len = 3 if idx == 2 else 2
        pattern = [rng.randint(0, k - 1) for _ in range(pattern_len)]
        initial = [rng.randint(0, k - 1) for _ in edges]
        cases.append((n, edges, initial, pattern, k))
    return cases
