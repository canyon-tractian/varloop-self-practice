SPEC = '''
xor_state_grid_color_path_minimax(rows, cols, edges, vertex_colors, start, end, target_xor, color_budget)

Return the minimum possible maximum edge weight over all simple directed paths from start to end in a directed grid graph.

Definitions:
- Cell index is r * cols + c for row r and column c.
- vertex_colors has length rows * cols; vertex_colors[i] is the color of cell i.
- edges is a list of directed triples (u, v, w), where u and v are cell indices and w is a nonnegative integer edge weight.
- A path is a sequence v0, v1, ..., vk of distinct cells with v0 = start, vk = end, and edges (v_i, v_{i+1}, w_i).
- The xor_state of a path is xor of vertex_colors[v_i] for every cell v_i on the path, including start and end.
- The used colors are the set {vertex_colors[v_i] : v_i on the path}.
- A path is valid iff xor_state == target_xor and len(used colors) <= color_budget.
- The cost of a path is the maximum edge weight on it; a zero-edge path has cost 0.
- Return the minimum cost over valid paths, or -1 if no valid path exists.

Input limits:
- 1 <= rows, cols <= 40.
- 0 <= len(edges) <= 12000.
- 0 <= vertex_colors[i] <= 7.
- 0 <= start, end < rows * cols.
- 0 <= target_xor <= 255.
- 0 <= color_budget <= 3.
- The solution must handle the largest sizes in about a second.

Worked example:
xor_state_grid_color_path_minimax(1, 3, [(0, 1, 4), (1, 2, 2)], [1, 2, 1], 0, 2, 2, 2)
returns 4, because the only path is 0 -> 1 -> 2, its xor_state is 1 ^ 2 ^ 1 = 2, its used colors are {1, 2}, and its maximum edge weight is 4.
'''

ENTRY = "xor_state_grid_color_path_minimax"

def brute(rows, cols, edges, vertex_colors, start, end, target_xor, color_budget):
    n = rows * cols
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    visited = [False] * n
    best = None

    def dfs(u, xor_state, used, max_weight):
        nonlocal best
        if u == end:
            if xor_state == target_xor and len(used) <= color_budget:
                if best is None or max_weight < best:
                    best = max_weight
            return
        for v, w in adj[u]:
            if visited[v]:
                continue
            c = vertex_colors[v]
            new_used = used | {c}
            if len(new_used) > color_budget:
                continue
            visited[v] = True
            dfs(v, xor_state ^ c, new_used, max(max_weight, w))
            visited[v] = False

    visited[start] = True
    dfs(start, vertex_colors[start], {vertex_colors[start]}, 0)
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (1, 1, [], [5], 0, 0, 5, 1),
        (1, 1, [], [5], 0, 0, 6, 1),
        (1, 1, [], [5], 0, 0, 5, 0),
        (1, 2, [(0, 1, 7)], [1, 2], 0, 1, 3, 2),
        (1, 2, [(0, 1, 7)], [1, 2], 0, 1, 4, 2),
        (1, 2, [(0, 1, 7)], [1, 2], 0, 1, 3, 1),
        (1, 2, [(0, 1, 7)], [1, 1], 0, 1, 0, 1),
        (1, 3, [(0, 1, 4), (1, 2, 2)], [1, 2, 1], 0, 2, 2, 2),
        (1, 3, [(0, 1, 4), (1, 2, 2)], [1, 2, 1], 0, 2, 3, 2),
        (2, 2, [(0, 1, 1), (1, 3, 2), (0, 2, 3), (2, 3, 4)], [0, 1, 2, 3], 0, 3, 1, 2),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 3, 1, 2),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 3, 2, 2),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 3, 2, 1),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 3, 0, 3),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 3, 2, 3),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 0, 0, 3),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 0, 0, 0),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 3, 0, 3, 3),
        (2, 2, [(0, 1, 5), (1, 3, 1), (0, 2, 2), (2, 3, 9)], [0, 1, 2, 3], 0, 3, 5, 3),
        (1, 3, [(0, 1, 1), (1, 2, 1), (0, 2, 10)], [7, 7, 7], 0, 2, 7, 1),
    ]

    while len(cases) < 30:
        rows = rng.choice([1, 2])
        cols = rng.choice([1, 2, 3])
        n = rows * cols
        colors = [rng.randint(0, 2) for _ in range(n)]
        edges = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.25:
                    edges.append((u, v, rng.randint(0, 9)))
        start = rng.randrange(n)
        end = rng.randrange(n)
        target = rng.randint(0, 3)
        budget = rng.randint(0, 2)
        cases.append((rows, cols, edges, colors, start, end, target, budget))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        rows = 40
        cols = 40
        n = rows * cols
        colors = [rng.randint(0, 7) for _ in range(n)]
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, 1))
        while len(edges) < 12000:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            edges.append((u, v, rng.randint(1, 100)))
        start = 0
        end = n - 1
        target = rng.randint(0, 255)
        budget = rng.randint(1, 3)
        cases.append((rows, cols, edges, colors, start, end, target, budget))
    return cases
