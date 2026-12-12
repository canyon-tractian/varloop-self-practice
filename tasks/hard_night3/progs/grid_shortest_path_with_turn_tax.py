SPEC = '''grid_shortest_path_with_turn_tax(grid, start, finish, turn)

Find the minimum-weight path from start to finish on a grid.

grid is a nonempty list of equal-length rows. Each cell is either -1 (blocked) or a nonnegative integer cell weight from 0 to 9. start and finish are (row, col) tuples of walkable cells. turn is a 4x4 list of nonnegative integer turn costs from 0 to 20.

Directions are: 0 = up (row - 1, same col), 1 = right (same row, col + 1), 2 = down (row + 1, same col), 3 = left (same row, col - 1).

A path is a sequence of adjacent walkable cells from start to finish with no repeated cell. If the path moves in directions d_1, ..., d_k, its cost is:

    sum(grid[cell] for cell in the cells entered after start)
    + sum(turn[d_{i-1}][d_i] for i = 2..k)

The first move has no turn cost. If start == finish, the cost is 0. Return the minimum possible cost, or -1 if no path exists.

Limits: grid up to 200x200, cell weights 0..9, turn costs 0..20. A correct solution must handle the largest sizes in about a second.

Worked example:
grid = [[0, 0], [0, 1]]
start = (0, 0)
finish = (1, 1)
turn = [[0, 10, 0, 10],
        [10, 0, 3, 10],
        [0, 4, 0, 0],
        [10, 0, 0, 0]]
The right-then-down path costs 0 + 1 + turn[1][2] = 4. The down-then-right path costs 0 + 1 + turn[2][1] = 5. Return 4.
'''

ENTRY = "grid_shortest_path_with_turn_tax"

def brute(grid, start, finish, turn):
    if not grid:
        return -1
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if rows == 0 or cols == 0:
        return -1
    if grid[start[0]][start[1]] == -1 or grid[finish[0]][finish[1]] == -1:
        return -1
    if start == finish:
        return 0

    dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    best = None
    visited = set([start])

    def rec(r, c, prev_dir, cost):
        nonlocal best
        if (r, c) == finish:
            if best is None or cost < best:
                best = cost
            return
        for d, (dr, dc) in enumerate(dirs):
            nr, nc = r + dr, c + dc
            if nr < 0 or nc < 0 or nr >= rows or nc >= cols:
                continue
            value = grid[nr][nc]
            if value == -1:
                continue
            if (nr, nc) in visited:
                continue
            turn_cost = 0 if prev_dir is None else turn[prev_dir][d]
            visited.add((nr, nc))
            rec(nr, nc, d, cost + value + turn_cost)
            visited.remove((nr, nc))

    rec(start[0], start[1], None, 0)
    return -1 if best is None else best

def gen_small(rng):
    zeros = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    example_turn = [[0, 10, 0, 10], [10, 0, 3, 10], [0, 4, 0, 0], [10, 0, 0, 0]]
    tuples = [
        ([[0]], (0, 0), (0, 0), zeros),
        ([[7]], (0, 0), (0, 0), zeros),
        ([[0, 0], [0, 1]], (0, 0), (1, 1), example_turn),
        ([[0, 0], [0, 1]], (0, 0), (1, 1), zeros),
        ([[0, 0, 0], [0, -1, 0], [0, 0, 0]], (0, 0), (2, 2), zeros),
        ([[0, -1], [-1, 0]], (0, 0), (1, 1), zeros),
        ([[0, 0], [0, 0]], (0, 0), (1, 1), [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15]]),
        ([[9, 9], [9, 9]], (0, 0), (1, 1), zeros),
        ([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], (0, 0), (3, 3), zeros),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], (0, 0), (2, 2), [[0, 5, 0, 5], [5, 0, 5, 0], [0, 5, 0, 5], [5, 0, 5, 0]]),
    ]
    for _ in range(20):
        h = rng.randint(1, 3)
        w = rng.randint(1, 3)
        grid = [[rng.choice([0, 1, 5, 9, -1]) for _ in range(w)] for _ in range(h)]
        grid[0][0] = 0
        grid[h - 1][w - 1] = 0
        turn = [[rng.randint(0, 10) for _ in range(4)] for _ in range(4)]
        tuples.append((grid, (0, 0), (h - 1, w - 1), turn))
    return tuples

def gen_large(rng):
    zeros = [[0 for _ in range(200)] for _ in range(200)]
    ones = [[1 for _ in range(200)] for _ in range(200)]
    turn_zero = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    turn_nonzero = [[0, 7, 0, 7], [7, 0, 2, 7], [0, 3, 0, 0], [7, 0, 0, 0]]
    return [
        (zeros, (0, 0), (199, 199), turn_zero),
        (ones, (0, 0), (199, 199), turn_zero),
        (zeros, (0, 0), (199, 199), turn_nonzero),
    ]
