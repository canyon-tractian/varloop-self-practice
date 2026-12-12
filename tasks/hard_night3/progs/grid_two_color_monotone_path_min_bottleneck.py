SPEC = '''
grid_two_color_monotone_path_min_bottleneck

Signature:
grid_two_color_monotone_path_min_bottleneck(rows, cols, forbidden, edges)

Return:
- an integer: the minimum possible score of a valid monotone path from (0, 0) to (rows - 1, cols - 1);
- -1 if no valid path exists.

Rules:
- The grid has rows by cols cells.
- Moves are only right (dr, dc) = (0, 1) or down (dr, dc) = (1, 0).
- `forbidden` lists cells that may not be used, including possibly the start or end cell.
- `edges` is a list of tuples (r, c, dr, dc, cost, color), where (r, c) is the tail cell, (r + dr, c + dc) is the head cell, cost is an integer, and color is 'R' or 'B'.
- A path is valid only if it starts at (0, 0), ends at (rows - 1, cols - 1), uses only non-forbidden cells, and uses at least one red edge and at least one blue edge.
- For a valid path, define red_bottleneck as the maximum cost of red edges on the path and blue_bottleneck as the maximum cost of blue edges on the path.
- The path score is max(red_bottleneck, blue_bottleneck).
- Return the minimum score over all valid paths, or -1 if there is no valid path.

Input limits:
- 1 <= rows, cols <= 120.
- 1 <= cost <= 1_000_000_000.
- `forbidden` contains unique cells inside the grid.
- The solution must handle the largest allowed sizes in about one second.

Worked example:
rows = 2, cols = 3, forbidden = []
edges = [
    (0, 0, 0, 1, 10, 'R'),
    (0, 1, 0, 1, 20, 'B'),
    (1, 0, 0, 1, 30, 'B'),
    (1, 1, 0, 1, 40, 'R'),
    (0, 0, 1, 0, 5, 'B'),
    (0, 1, 1, 0, 7, 'R'),
    (0, 2, 1, 0, 50, 'B'),
]
Return 40.
'''

ENTRY = "grid_two_color_monotone_path_min_bottleneck"

def brute(rows, cols, forbidden, edges):
    if rows <= 0 or cols <= 0:
        return -1
    forb = set(forbidden)
    start = (0, 0)
    goal = (rows - 1, cols - 1)
    if start in forb or goal in forb:
        return -1

    adj = {}
    for r, c, dr, dc, cost, color in edges:
        tail = (r, c)
        head = (r + dr, c + dc)
        if tail in forb or head in forb:
            continue
        adj.setdefault(tail, []).append((head, cost, color))

    best = [None]

    def dfs(u, red_max, blue_max, has_red, has_blue):
        if u == goal:
            if has_red and has_blue:
                score = max(red_max, blue_max)
                if best[0] is None or score < best[0]:
                    best[0] = score
            return
        for v, cost, color in adj.get(u, []):
            if color == 'R':
                dfs(v, max(red_max, cost), blue_max, True, has_blue)
            else:
                dfs(v, red_max, max(blue_max, cost), has_red, True)

    dfs(start, 0, 0, False, False)
    return -1 if best[0] is None else best[0]

def gen_small(rng):
    cases = []
    cases.append((0, 0, [], []))
    cases.append((1, 1, [], []))
    cases.append((1, 1, [(0, 0)], []))
    cases.append((2, 2, [], [
        (0, 0, 0, 1, 5, 'R'),
        (0, 0, 1, 0, 3, 'B'),
        (0, 1, 1, 0, 4, 'R'),
        (1, 0, 0, 1, 6, 'B'),
    ]))
    cases.append((2, 3, [], [
        (0, 0, 0, 1, 10, 'R'),
        (0, 1, 0, 1, 20, 'B'),
        (1, 0, 0, 1, 30, 'B'),
        (1, 1, 0, 1, 40, 'R'),
        (0, 0, 1, 0, 5, 'B'),
        (0, 1, 1, 0, 7, 'R'),
        (0, 2, 1, 0, 50, 'B'),
    ]))
    cases.append((2, 2, [(0, 1)], [
        (0, 0, 0, 1, 1, 'R'),
        (0, 0, 1, 0, 2, 'B'),
        (0, 1, 1, 0, 3, 'R'),
        (1, 0, 0, 1, 4, 'B'),
    ]))

    while len(cases) < 25:
        r = rng.randint(1, 3)
        c = rng.randint(1, 3)
        forbidden = [
            (i, j)
            for i in range(r)
            for j in range(c)
            if rng.random() < 0.15
        ]
        edges = []
        for i in range(r):
            for j in range(c):
                if j + 1 < c:
                    edges.append((i, j, 0, 1, rng.randint(1, 10), rng.choice(['R', 'B'])))
                if i + 1 < r:
                    edges.append((i, j, 1, 0, rng.randint(1, 10), rng.choice(['R', 'B'])))
        cases.append((r, c, forbidden, edges))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        r = 120
        c = 120
        forbidden = [
            (i, j)
            for i in range(r)
            for j in range(c)
            if rng.random() < 0.02 and (i, j) not in ((0, 0), (r - 1, c - 1))
        ]
        edges = []
        for i in range(r):
            for j in range(c):
                if j + 1 < c:
                    edges.append((i, j, 0, 1, rng.randint(1, 1_000_000_000), rng.choice(['R', 'B'])))
                if i + 1 < r:
                    edges.append((i, j, 1, 0, rng.randint(1, 1_000_000_000), rng.choice(['R', 'B'])))
        cases.append((r, c, forbidden, edges))
    return cases
