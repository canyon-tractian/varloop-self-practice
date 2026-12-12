import random

SPEC = '''
cadence_grid_monotone_path_count(grid, forbidden, max_length)

grid is a nonempty rectangular list of lists of integers. From cell (i, j), a path may move one step right to (i, j + 1) using move 'R', or one step down to (i + 1, j) using move 'D'. The start is (0, 0) and the sink is (len(grid) - 1, len(grid[0]) - 1).

Path length is the sum of grid[i][j] over every cell visited, including the start and the sink. The move string is the sequence of moves made. The path is valid only if the move string does not contain the nonempty string `forbidden` as a substring and the path length is at most `max_length`.

Return the number of valid monotone paths from start to sink as an integer.

Limits: 1 <= rows, cols <= 60; grid values are integers from 0 to 9; `forbidden` is nonempty, length at most 3, over {'R', 'D'}; `max_length` is an integer from 0 to 150. The solution must handle the largest inputs in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
forbidden = "RD"
max_length = 10

The two monotone paths are:
- "RD": cells 1, 2, 4, length 7, move string "RD", invalid because it contains "RD".
- "DR": cells 1, 3, 4, length 8, move string "DR", valid.

Return 1.
'''

ENTRY = "cadence_grid_monotone_path_count"

def brute(grid, forbidden, max_length):
    if not grid or not grid[0]:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    def rec(i, j, length, move_str):
        nonlocal count
        if length > max_length:
            return
        if i == rows - 1 and j == cols - 1:
            if forbidden not in move_str:
                count += 1
            return
        for di, dj, move in ((0, 1, 'R'), (1, 0, 'D')):
            ni, nj = i + di, j + dj
            if ni < rows and nj < cols:
                rec(ni, nj, length + grid[ni][nj], move_str + move)

    rec(0, 0, grid[0][0], "")
    return count

def gen_small(rng):
    fixed = [
        ([[0]], "R", 0),
        ([[5]], "R", 4),
        ([[5]], "R", 5),
        ([[1, 2]], "D", 3),
        ([[1, 2]], "R", 3),
        ([[1], [2]], "R", 3),
        ([[1], [2]], "D", 3),
        ([[1, 2], [3, 4]], "RD", 10),
        ([[1, 2], [3, 4]], "DR", 10),
        ([[1, 2], [3, 4]], "RR", 10),
        ([[1, 2], [3, 4]], "RD", 7),
        ([[1, 2], [3, 4]], "RD", 8),
        ([[0, 0], [0, 0]], "RR", 0),
        ([[0, 0], [0, 0]], "RD", 0),
        ([[2, 2], [2, 2]], "R", 5),
        ([[2, 2], [2, 2]], "D", 5),
        ([[1, 1, 1]], "R", 3),
        ([[1, 1, 1]], "D", 3),
        ([[1], [1], [1]], "D", 3),
        ([[1], [1], [1]], "R", 3),
    ]
    random_tuples = []
    for _ in range(10):
        rows = rng.randint(1, 3)
        cols = rng.randint(1, 3)
        grid = [[rng.randint(0, 3) for _ in range(cols)] for _ in range(rows)]
        forbidden = rng.choice(["R", "D", "RR", "DR", "RD"])
        max_length = rng.randint(0, 12)
        random_tuples.append((grid, forbidden, max_length))
    return fixed + random_tuples

def gen_large(rng):
    def rand_grid(rows, cols, lo, hi):
        return [[rng.randint(lo, hi) for _ in range(cols)] for _ in range(rows)]

    return [
        (rand_grid(60, 60, 0, 5), "RR", 150),
        (rand_grid(60, 60, 1, 3), "DR", 120),
        (rand_grid(60, 60, 0, 2), "RRR", 100),
    ]
