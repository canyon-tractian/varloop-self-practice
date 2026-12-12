SPEC = '''
grid_path_weight_xor_parity_count(grid, parity)

You are given a rectangular grid of integers. Each cell is either blocked (-1) or has a nonnegative weight from 0 to 255. A path starts at any nonblocked cell in row 0 and ends at any nonblocked cell in the last row. From a cell, a path may move one cell down or one cell right. It may not enter a blocked cell.

The path length is the number of cells visited. The cell-weight xor is the bitwise XOR of the weights of the visited cells. Return the number of paths whose cell-weight xor is even and whose path length parity equals `parity`. `parity` is 0 for even length and 1 for odd length.

Input size limits: 1 <= number of rows <= 300, 1 <= number of columns <= 300, weights are 0..255, blocked cells are -1, and `parity` is 0 or 1. The solution must handle the largest sizes in about one second.

Worked example:
grid_path_weight_xor_parity_count([[1, 2], [3, 4]], 0) == 2
grid_path_weight_xor_parity_count([[1, 2], [3, 4]], 1) == 1
'''

ENTRY = "grid_path_weight_xor_parity_count"

def brute(grid, parity):
    n = len(grid)
    if n == 0:
        return 0
    m = len(grid[0]) if grid[0] else 0
    if m == 0:
        return 0

    count = 0

    def dfs(i, j, xor, length):
        nonlocal count
        if i == n - 1:
            if grid[i][j] == -1:
                return
            if (xor & 1) == 0 and (length % 2) == parity:
                count += 1
            return
        if i + 1 < n and grid[i + 1][j] != -1:
            dfs(i + 1, j, xor ^ grid[i + 1][j], length + 1)
        if j + 1 < m and grid[i][j + 1] != -1:
            dfs(i, j + 1, xor ^ grid[i][j + 1], length + 1)

    for j in range(m):
        if grid[0][j] != -1:
            dfs(0, j, grid[0][j], 1)
    return count

def gen_small(rng):
    out = [
        ([], 0),
        ([[5]], 1),
        ([[5]], 0),
        ([[0]], 1),
        ([[0]], 0),
        ([[-1]], 1),
        ([[1, 2], [3, 4]], 0),
        ([[1, 2], [3, 4]], 1),
        ([[0, 0], [0, 0]], 0),
        ([[0, 0], [0, 0]], 1),
        ([[1, 1], [1, 1]], 0),
        ([[1, 1], [1, 1]], 1),
        ([[2, 4], [6, 8]], 0),
        ([[2, 4], [6, 8]], 1),
        ([[1, 0], [0, 1]], 0),
        ([[1, 0], [0, 1]], 1),
        ([[-1, 1], [1, -1]], 0),
        ([[-1, 1], [1, -1]], 1),
        ([[1, -1], [-1, 1]], 0),
        ([[1, -1], [-1, 1]], 1),
        ([[3, 5, 7], [9, 11, 13]], 0),
        ([[3, 5, 7], [9, 11, 13]], 1),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 0),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], 0),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], 1),
    ]
    for _ in range(8):
        n = rng.choice([2, 3])
        m = rng.choice([2, 3])
        grid = []
        for _ in range(n):
            row = []
            for _ in range(m):
                if rng.random() < 0.12:
                    row.append(-1)
                else:
                    row.append(rng.randint(0, 7))
            grid.append(row)
        out.append((grid, rng.randint(0, 1)))
    return out

def gen_large(rng):
    def make(n, m, block_p):
        grid = []
        for _ in range(n):
            row = []
            for _ in range(m):
                if rng.random() < block_p:
                    row.append(-1)
                else:
                    row.append(rng.randint(0, 255))
            grid.append(row)
        return grid

    return [
        (make(300, 300, 0.0), 0),
        (make(250, 300, 0.01), 1),
        (make(300, 250, 0.02), 0),
    ]
