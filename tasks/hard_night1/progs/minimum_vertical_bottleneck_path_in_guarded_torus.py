SPEC = '''
minimum_vertical_bottleneck_path_in_guarded_torus(n, m, guards, source, target)

You are given an undirected unweighted grid of size n by m on a torus. Cells are indexed by 0-based row and column. The grid wraps around both axes: the cell above row 0 is row n-1, and the cell to the right of column m-1 is column 0.

Each cell has latency 1 if it is listed in guards, and latency 0 otherwise. guards is a list of unique [row, column] cells. source and target are [row, column] cells.

Adjacency is 4-neighbor on the torus. Horizontal edges connect (r, c) to (r, (c + 1) % m) and (r, (c - 1) % m), ignoring self-loops when m == 1. Vertical edges connect (r, c) to ((r + 1) % n, c) and ((r - 1) % n, c), ignoring self-loops when n == 1.

Horizontal edges do not contribute to the bottleneck value. A vertical edge between (r, c) and (r + 1) % n, c has weight 1 + latency(r, c) + latency((r + 1) % n, c). The bottleneck value of a path is the maximum weight of the vertical edges used by that path; if the path uses no vertical edge, its bottleneck value is 0.

Return the minimum bottleneck value over all simple paths from source to target.

Input limits: 1 <= n, m <= 200. guards contains unique valid cells. source and target are valid cells. The solution must handle the largest sizes in about a second.

Worked example:
minimum_vertical_bottleneck_path_in_guarded_torus(2, 2, [[0, 0]], [0, 0], [1, 1])
returns 1. The path (0, 0) -> (0, 1) -> (1, 1) uses only a vertical edge of weight 1, so the minimum bottleneck value is 1.
'''

ENTRY = "minimum_vertical_bottleneck_path_in_guarded_torus"

def brute(n, m, guards, source, target):
    latency = [[0 for _ in range(m)] for _ in range(n)]
    for r, c in guards:
        latency[r][c] = 1

    def neighbors(cell):
        r, c = cell
        result = set()
        if m > 1:
            for j in {(c + 1) % m, (c - 1) % m}:
                if j != c:
                    result.add(((r, j), False, 0))
        if n > 1:
            for i in {(r + 1) % n, (r - 1) % n}:
                if i != r:
                    weight = 1 + latency[r][c] + latency[i][c]
                    result.add(((i, c), True, weight))
        return list(result)

    best = None

    def dfs(cell, visited, current):
        nonlocal best
        if cell == target:
            if best is None or current < best:
                best = current
            return
        for nxt, is_vertical, weight in neighbors(cell):
            if nxt in visited:
                continue
            if is_vertical:
                new_current = max(current, weight)
            else:
                new_current = current
            visited.add(nxt)
            dfs(nxt, visited, new_current)
            visited.remove(nxt)

    if source == target:
        return 0
    dfs(tuple(source), {tuple(source)}, 0)
    return best

def gen_small(rng):
    return [
        (1, 1, [], [0, 0], [0, 0]),
        (1, 1, [[0, 0]], [0, 0], [0, 0]),
        (1, 2, [], [0, 0], [0, 1]),
        (1, 2, [[0, 0]], [0, 0], [0, 1]),
        (1, 3, [[0, 0]], [0, 0], [0, 1]),
        (2, 1, [], [0, 0], [1, 0]),
        (2, 1, [[0, 0]], [0, 0], [1, 0]),
        (3, 1, [[0, 0]], [0, 0], [1, 0]),
        (2, 2, [], [0, 0], [1, 1]),
        (2, 2, [[0, 0]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [0, 1]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [1, 1]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [1, 0]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [0, 1], [1, 0]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [0, 1], [1, 0], [1, 1]], [0, 0], [1, 1]),
        (2, 2, [], [0, 0], [0, 0]),
        (2, 2, [[0, 0]], [0, 0], [0, 0]),
        (2, 2, [[0, 0]], [0, 0], [0, 1]),
        (2, 2, [[0, 0]], [0, 0], [1, 0]),
        (2, 2, [[0, 1]], [0, 0], [1, 1]),
        (2, 2, [[1, 1]], [0, 0], [1, 1]),
        (2, 2, [[1, 0]], [0, 0], [1, 1]),
        (2, 2, [[0, 1], [1, 0]], [0, 0], [1, 1]),
        (2, 2, [[0, 1], [1, 1]], [0, 0], [1, 1]),
        (2, 2, [[1, 0], [1, 1]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [1, 1], [0, 1]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [1, 1], [1, 0]], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [0, 1], [1, 0], [1, 1]], [0, 1], [1, 0]),
        (2, 2, [], [0, 0], [1, 0]),
        (2, 2, [], [0, 0], [0, 1]),
        (2, 2, [], [0, 0], [1, 1]),
        (2, 2, [[0, 0], [0, 1], [1, 0], [1, 1]], [1, 1], [0, 0]),
        (2, 2, [[0, 1], [1, 0], [1, 1]], [0, 0], [1, 1]),
    ]

def gen_large(rng):
    n = 200
    m = 200
    all_cells = [[i // m, i % m] for i in range(n * m)]
    random_guards = [[i // m, i % m] for i in rng.sample(range(n * m), 10000)]
    return [
        (n, m, random_guards, [0, 0], [n - 1, m - 1]),
        (n, m, all_cells, [0, 0], [n - 1, m - 1]),
        (n, m, [], [0, 0], [n - 1, m - 1]),
    ]
