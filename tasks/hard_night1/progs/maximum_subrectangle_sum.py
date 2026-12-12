SPEC = '''maximum_subrectangle_sum(grid): Given a two-dimensional integer grid, return the maximum sum of any axis-aligned subrectangle.

grid is a list of rows; each row is a list of integers. All rows in a nonempty grid have the same length. The grid may be empty: it may have zero rows, or a row with zero columns. Integer values are between -1000 and 1000 inclusive. The grid has at most 400 rows and at most 400 columns. A subrectangle is any contiguous block of rows and columns, including a single cell. The returned value is the maximum possible sum over all nonempty subrectangles; for an empty grid return 0. If all values are negative, the answer is the largest single cell value.

Example:
grid = [[1, -2, 3], [4, 5, -6], [-7, 8, 9]]
maximum_subrectangle_sum(grid) == 17
'''

ENTRY = "maximum_subrectangle_sum"

def brute(grid):
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if rows == 0 or cols == 0:
        return 0
    best = None
    for r1 in range(rows):
        for r2 in range(r1, rows):
            for c1 in range(cols):
                for c2 in range(c1, cols):
                    total = 0
                    for r in range(r1, r2 + 1):
                        row = grid[r]
                        for c in range(c1, c2 + 1):
                            total += row[c]
                    if best is None or total > best:
                        best = total
    return best

def gen_small(rng):
    grids = [
        [],
        [[]],
        [[0]],
        [[5]],
        [[-7]],
        [[1, -2, 3], [4, 5, -6], [-7, 8, 9]],
        [[1, 1], [1, 1]],
        [[2, 2], [2, 2]],
        [[-1000, -1000], [-1000, -1000]],
        [[1000, 1000], [1000, 1000]],
        [[-5, -1, -9], [-2, -3, -4]],
        [[3, -1, 2], [-1, 4, -1], [2, -1, 3]],
        [[0, 0, 0], [0, 0, 0]],
        [[1, 2, 3], [4, 5, 6]],
        [[-1, -2], [-3, -4]],
        [[7, -8, 9], [-10, 11, -12], [13, -14, 15]],
        [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
        [[-2, -1, -3], [-4, -5, -6], [-7, -8, -9]],
        [[1, 2, 3, 4]],
        [[1], [2], [3], [4]],
    ]
    for _ in range(10):
        h = rng.randint(1, 3)
        w = rng.randint(1, 3)
        grids.append([[rng.randint(-20, 20) for _ in range(w)] for _ in range(h)])
    return [(grid,) for grid in grids]

def gen_large(rng):
    grids = [
        [[rng.randint(-1000, 1000) for _ in range(400)] for _ in range(400)],
        [[1000 if (r + c) % 2 == 0 else -1000 for c in range(400)] for r in range(400)],
        [[-1000] * 400 for _ in range(400)],
    ]
    return [(grid,) for grid in grids]
