SPEC = '''
minimum_xor_route_cover_in_sparse_grid(rows, cols, edges, forbidden, start, target, target_xor)

Cells are indexed by cell = r * cols + c. Edges go only from a cell to the adjacent cell to its right or the adjacent cell below it. Each edge is a tuple (u, v, weight, xor), where weight is a nonnegative integer and xor is 0 or 1. The xor of a route is the bitwise xor of the xor values of its traversed edges. Forbidden cells may not be entered. start and target are not forbidden. target_xor is 0 or 1.

Return a tuple (cost, path) where path is a list of cell indices from start to target, cost is the sum of edge weights, and the route xor equals target_xor, choosing a minimum cost. If no such route exists, return None. If several routes have the same minimum cost, any of them may be returned.

Limits: rows and cols are at most 200; at most 100000 edges; weights are at most 10^9; forbidden cells at most 1000; xor values are 0 or 1. The solution must handle the largest allowed inputs in about one second.

Worked example:
rows=2, cols=2,
edges=[(0, 1, 3, 0), (1, 3, 4, 1), (0, 2, 5, 1), (2, 3, 6, 0)],
forbidden=[], start=0, target=3, target_xor=1.
The route 0 -> 1 -> 3 has cost 3 + 4 = 7 and xor 0 ^ 1 = 1. The route 0 -> 2 -> 3 has cost 11 and xor 1 ^ 0 = 1. Return (7, [0, 1, 3]).
'''

ENTRY = "minimum_xor_route_cover_in_sparse_grid"

def brute(rows, cols, edges, forbidden, start, target, target_xor):
    adj = {}
    for u, v, weight, xor in edges:
        adj.setdefault(u, []).append((v, weight, xor))

    forbidden_set = set(forbidden)
    if start in forbidden_set or target in forbidden_set:
        return None

    best_cost = None
    best_path = None
    path = [start]

    def dfs(u, cost, xor):
        nonlocal best_cost, best_path
        if u == target:
            if xor == target_xor:
                if best_cost is None or cost < best_cost:
                    best_cost = cost
                    best_path = list(path)
            return
        for v, weight, ex in adj.get(u, []):
            if v in forbidden_set:
                continue
            path.append(v)
            dfs(v, cost + weight, xor ^ ex)
            path.pop()

    dfs(start, 0, 0)
    if best_cost is None:
        return None
    return (best_cost, best_path)

def gen_small(rng):
    tuples = [
        (1, 1, [], [], 0, 0, 0),
        (1, 1, [], [], 0, 0, 1),
        (1, 2, [(0, 1, 7, 1)], [], 0, 1, 1),
        (1, 2, [(0, 1, 7, 1)], [], 0, 1, 0),
        (2, 2, [(0, 1, 3, 0), (1, 3, 4, 1), (0, 2, 5, 1), (2, 3, 6, 0)], [], 0, 3, 1),
        (2, 2, [(0, 1, 1, 0), (1, 3, 1, 0), (0, 2, 1, 0), (2, 3, 1, 0)], [], 0, 3, 0),
        (2, 2, [(0, 1, 1, 0), (1, 3, 1, 0), (0, 2, 1, 0), (2, 3, 1, 0)], [1, 2], 0, 3, 0),
        (2, 2, [(0, 1, 9, 1), (1, 3, 9, 1), (0, 2, 9, 1), (2, 3, 9, 1)], [], 0, 3, 0),
        (1, 3, [(0, 1, 2, 0), (1, 2, 3, 1)], [], 0, 2, 1),
        (1, 3, [(0, 1, 2, 0), (1, 2, 3, 1)], [], 0, 2, 0),
        (3, 1, [(0, 1, 4, 1), (1, 2, 5, 1)], [], 0, 2, 0),
        (3, 1, [(0, 1, 4, 1), (1, 2, 5, 1)], [], 0, 2, 1),
        (2, 2, [(0, 1, 1000000000, 0), (1, 3, 1000000000, 0), (0, 2, 1000000000, 0), (2, 3, 1000000000, 0)], [], 0, 3, 0),
        (2, 2, [(0, 1, 0, 0), (1, 3, 0, 0), (0, 2, 0, 0), (2, 3, 0, 0)], [], 0, 3, 0),
        (2, 2, [(0, 1, 1, 1), (1, 3, 1, 1), (0, 2, 1, 1), (2, 3, 1, 1)], [], 0, 3, 1),
        (2, 2, [(0, 1, 1, 1), (1, 3, 1, 1), (0, 2, 1, 1), (2, 3, 1, 1)], [], 0, 3, 0),
    ]

    for _ in range(15):
        rows = rng.randint(1, 3)
        cols = rng.randint(1, 3)
        edges = []
        for r in range(rows):
            for c in range(cols):
                u = r * cols + c
                if c + 1 < cols:
                    edges.append((u, u + 1, rng.randint(0, 20), rng.randint(0, 1)))
                if r + 1 < rows:
                    edges.append((u, u + cols, rng.randint(0, 20), rng.randint(0, 1)))
        target = rows * cols - 1
        forbidden = []
        for cell in range(rows * cols):
            if cell not in (0, target) and rng.random() < 0.15:
                forbidden.append(cell)
        tuples.append((rows, cols, edges, forbidden, 0, target, rng.randint(0, 1)))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        rows = 200
        cols = 200
        edges = []
        for r in range(rows):
            for c in range(cols):
                u = r * cols + c
                if c + 1 < cols:
                    edges.append((u, u + 1, rng.randint(1, 1000000000), rng.randint(0, 1)))
                if r + 1 < rows:
                    edges.append((u, u + cols, rng.randint(1, 1000000000), rng.randint(0, 1)))
        target = rows * cols - 1
        forbidden = []
        while len(forbidden) < 80:
            cell = rng.randrange(rows * cols)
            if cell in (0, target) or cell in forbidden:
                continue
            forbidden.append(cell)
        tuples.append((rows, cols, edges, forbidden, 0, target, rng.randint(0, 1)))
    return tuples
