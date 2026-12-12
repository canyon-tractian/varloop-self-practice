SPEC = """edge_coloring_with_banned_color_and_length_cost(n, edges, lengths, colors, color_costs, banned_pairs)

Input:
- n is the number of vertices, indexed 0..n-1.
- edges is a list of undirected edges [u, v]. The graph is a tree, so len(edges) == n - 1 for n >= 1.
- lengths is a list of positive integers, one per edge.
- colors is a list of color labels; only their order matters. Let k = len(colors). Colors are used as indices 0..k-1.
- color_costs is a list of k positive integers.
- banned_pairs is a list of unordered color pairs [i, j], normalized as i <= j. If two incident edges at a vertex have colors i and j, that pair is forbidden.

Cost:
- Coloring edge e with color c costs lengths[e] * color_costs[c].
- The total cost is the sum over all edges.

Constraint:
- For every vertex, no two incident edges may have a banned unordered color pair.

Return:
- A tuple (minimum_total_cost, coloring), where coloring is a list of length len(edges) containing the chosen color index for each edge.
- If multiple optimal colorings exist, return any one of them.
- If no valid coloring exists, return None.

Input size limits:
- n up to 4000, k up to 5, m = n - 1.
- lengths and color_costs are positive integers up to 1000.
- banned_pairs contains at most all unordered pairs of colors.
- A correct solution must handle three large inputs in about one second total.

Worked example:
edge_coloring_with_banned_color_and_length_cost(3, [[0, 1], [1, 2]], [2, 3], [0, 1], [10, 1], [[0, 1]])
returns (5, [1, 1]).
"""

ENTRY = "edge_coloring_with_banned_color_and_length_cost"


def brute(n, edges, lengths, color_costs, colors, banned_pairs):
    k = len(colors)
    m = len(edges)
    banned = set()
    for pair in banned_pairs:
        a, b = pair
        banned.add((min(a, b), max(a, b)))

    adj = [[] for _ in range(n)]
    for ei, edge in enumerate(edges):
        u, v = edge
        adj[u].append(ei)
        adj[v].append(ei)

    best = None
    best_coloring = None
    for coloring in itertools.product(range(k), repeat=m):
        ok = True
        for v in range(n):
            inc = adj[v]
            for ii in range(len(inc)):
                for jj in range(ii + 1, len(inc)):
                    pair = tuple(sorted((coloring[inc[ii]], coloring[inc[jj]])))
                    if pair in banned:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if not ok:
            continue
        cost = 0
        for ei in range(m):
            cost += lengths[ei] * color_costs[coloring[ei]]
        if best is None or cost < best:
            best = cost
            best_coloring = list(coloring)

    if best is None:
        return None
    return (best, best_coloring)


def gen_small(rng):
    cases = [
        (0, [], [], [0], [1], []),
        (1, [], [], [0], [1], []),
        (2, [[0, 1]], [5], [0, 1], [3, 4], []),
        (2, [[0, 1]], [5], [0, 1], [3, 4], [[0, 0]]),
        (3, [[0, 1], [1, 2]], [2, 3], [0, 1], [10, 1], [[0, 1]]),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 1, 1], [0, 1], [1, 1], [[0, 0]]),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 1, 1], [0, 1, 2], [1, 1, 1], [[0, 0]]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 1, 1], [0, 1], [1, 1], [[0, 1]]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 1, 1], [0, 1], [1, 2], []),
        (3, [[0, 1], [1, 2]], [1, 1], [0, 1], [5, 5], []),
        (3, [[0, 1], [1, 2]], [1, 1], [0, 1], [1, 1], [[0, 0], [0, 1], [1, 1]]),
        (5, [[0, 1], [0, 2], [0, 3], [0, 4]], [1, 1, 1, 1], [0, 1], [1, 1], [[0, 0]]),
        (5, [[0, 1], [0, 2], [0, 3], [0, 4]], [1, 1, 1, 1], [0, 1, 2], [1, 1, 1], [[0, 0], [1, 1]]),
        (2, [[0, 1]], [100], [0, 1], [1, 100], []),
        (3, [[0, 1], [1, 2]], [7, 9], [0, 1], [2, 3], [[0, 0]]),
        (3, [[0, 1], [1, 2]], [1, 1], [0, 1], [1, 100], [[0, 1]]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 1, 1], [0, 1], [1, 1], [[0, 1], [1, 1]]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 1, 1], [0, 1], [1, 1], [[0, 0]]),
        (6, [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]], [2, 3, 4, 5, 6], [0, 1, 2], [1, 2, 3], [[0, 1]]),
    ]

    for _ in range(10):
        n = rng.randint(1, 5)
        edges = []
        for i in range(1, n):
            j = rng.randrange(i)
            edges.append([j, i])
        k = rng.randint(2, 3)
        colors = list(range(k))
        lengths = [rng.randint(1, 5) for _ in edges]
        color_costs = [rng.randint(1, 5) for _ in range(k)]
        all_pairs = [(i, j) for i in range(k) for j in range(i, k)]
        banned = rng.sample(all_pairs, rng.randint(0, 2))
        cases.append((n, edges, lengths, colors, color_costs, [list(p) for p in banned]))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3500
        edges = []
        for i in range(1, n):
            j = rng.randrange(i)
            edges.append([j, i])
        k = 4
        colors = list(range(k))
        lengths = [rng.randint(1, 9) for _ in edges]
        color_costs = [rng.randint(1, 9) for _ in range(k)]
        all_pairs = [(i, j) for i in range(k) for j in range(i, k)]
        banned = rng.sample(all_pairs, 2)
        cases.append((n, edges, lengths, colors, color_costs, [list(p) for p in banned]))
    return cases
