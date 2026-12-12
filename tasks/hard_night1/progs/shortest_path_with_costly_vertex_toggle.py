SPEC = '''
Shortest path with costly vertex toggle.

Given a directed graph with vertices 0..n-1, a binary mode variable that starts at 0 at the start vertex, and a target vertex, find the minimum total traversal cost of a path from start to target.

Function signature:
shortest_path_with_costly_vertex_toggle(n, edges, toggle_vertices, toggle_cost, start, target)

Arguments:
- n: number of vertices.
- edges: list of (u, v, w0, w1). Traversing edge u -> v costs w0 if the current mode is 0, otherwise w1.
- toggle_vertices: list of distinct vertex indices. Entering a vertex v that is in toggle_vertices flips the mode (0 <-> 1) and adds toggle_cost to the cost. Entering any other vertex leaves the mode unchanged.
- toggle_cost: nonnegative integer cost added when entering a toggle vertex.
- start and target: valid vertex indices.
- Entering start does not incur toggle_cost.

Return value:
- The minimum total cost as an integer, or None if no path from start to target exists.
- If start == target, return 0.
- Edge weights and toggle_cost are nonnegative integers.

Input size limits:
- 1 <= n <= 2000.
- 0 <= len(edges) <= 20000.
- 0 <= len(toggle_vertices) <= n.
- 0 <= w0, w1, toggle_cost <= 10^9.
- start and target are valid vertex indices.
- The solution must handle the largest sizes in about one second.

Worked example:
n = 3
edges = [(0, 1, 5, 50), (1, 2, 5, 50)]
toggle_vertices = [1]
toggle_cost = 10
start = 0
target = 2

Start in mode 0. Traversing 0 -> 1 costs 5, vertex 1 is a toggle vertex so the mode flips to 1 and 10 is added. Traversing 1 -> 2 costs w1 = 50. Vertex 2 is not a toggle vertex. Total cost = 5 + 10 + 50 = 65.

Return 65.
'''

ENTRY = "shortest_path_with_costly_vertex_toggle"

def brute(n, edges, toggle_vertices, toggle_cost, start, target):
    toggle = set(toggle_vertices)
    adj = {}
    for edge in edges:
        u, v, w0, w1 = edge
        for mode in (0, 1):
            w = w0 if mode == 0 else w1
            flip = 1 if v in toggle else 0
            next_mode = mode ^ flip
            cost = w + (toggle_cost if flip else 0)
            adj.setdefault((u, mode), []).append(((v, next_mode), cost))

    best = None
    visited = set()

    def dfs(state, cost):
        nonlocal best
        if best is not None and cost >= best:
            return
        v, mode = state
        if v == target:
            if best is None or cost < best:
                best = cost
            return
        if state in visited:
            return
        visited.add(state)
        for next_state, edge_cost in adj.get(state, ()):
            dfs(next_state, cost + edge_cost)
        visited.remove(state)

    dfs((start, 0), 0)
    return best

def gen_small(rng):
    return [
        (1, [], [], 5, 0, 0),
        (2, [], [], 5, 0, 1),
        (2, [(0, 1, 3, 7)], [], 5, 0, 1),
        (2, [(0, 1, 3, 7)], [1], 5, 0, 1),
        (2, [(0, 1, 3, 7)], [1], 5, 0, 0),
        (2, [(0, 1, 3, 7), (1, 0, 2, 9)], [1], 4, 0, 1),
        (2, [(0, 1, 10, 1)], [1], 0, 0, 1),
        (2, [(0, 1, 2, 8)], [0], 3, 0, 1),
        (2, [(0, 1, 4, 6)], [1], 2, 0, 1),
        (3, [(0, 1, 1, 100), (1, 2, 1, 100)], [1], 10, 0, 2),
        (2, [(0, 1, 1, 1), (1, 0, 1, 1)], [], 0, 0, 1),
        (3, [(0, 2, 5, 5), (0, 1, 5, 5), (1, 2, 0, 0)], [], 0, 0, 2),
        (3, [(0, 2, 5, 5), (0, 1, 5, 5), (1, 2, 0, 0)], [1], 0, 0, 2),
        (2, [(0, 1, 9, 9)], [1], 0, 0, 1),
        (2, [(0, 1, 1, 1)], [1], 10 ** 9, 0, 1),
        (2, [(0, 1, 10 ** 9, 10 ** 9)], [], 0, 0, 1),
        (2, [(0, 1, 2, 8), (1, 0, 2, 8)], [0, 1], 3, 0, 1),
        (2, [(0, 1, 2, 8)], [0, 1], 3, 0, 1),
        (3, [(0, 1, 1, 1)], [2], 100, 0, 2),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1)], [2], 100, 0, 1),
        (3, [(0, 1, 0, 0), (1, 2, 100, 1)], [1], 0, 0, 2),
        (3, [(0, 1, 100, 1), (1, 2, 0, 0)], [1], 0, 0, 2),
        (3, [(0, 1, 5, 50), (1, 2, 5, 50)], [1], 10, 0, 2),
        (4, [(0, 1, 10, 10), (1, 2, 10, 10), (0, 2, 100, 100)], [1], 1, 0, 2),
        (2, [(0, 0, 5, 5), (0, 1, 1, 1)], [], 0, 0, 1),
        (2, [(0, 0, 5, 5), (0, 1, 1, 1)], [0], 3, 0, 1),
        (2, [(0, 1, 1, 1), (1, 1, 100, 100)], [1], 2, 0, 1),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 1, 1, 1)], [1], 0, 0, 2),
        (3, [(0, 1, 0, 0), (1, 2, 7, 9)], [2], 5, 0, 2),
        (4, [(0, 1, 2, 8), (1, 2, 3, 9), (2, 3, 4, 10)], [2], 1, 0, 3),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 2000
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)))
        while len(edges) < 17000:
            u = rng.randrange(n - 1)
            v = rng.randint(u + 1, n - 1)
            edges.append((u, v, rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)))
        while len(edges) < 20000:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            edges.append((u, v, rng.randint(1, 10 ** 9), rng.randint(1, 10 ** 9)))
        toggle_vertices = [i for i in range(n) if rng.random() < 0.4]
        toggle_cost = rng.randint(1, 10 ** 9)
        result.append((n, edges, toggle_vertices, toggle_cost, 0, n - 1))
    return result
