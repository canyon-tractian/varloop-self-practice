import itertools

SPEC = '''
minimum_path_with_turn_xor_parity(grid, allowed)

grid is a nonempty rectangular list of lists of nonnegative integers. It represents an n by m grid. allowed is a list containing zero or more values from {0, 1}.

Find a monotone path from cell (0, 0) to cell (n - 1, m - 1), using only moves right (increase column by 1) and down (increase row by 1). The path cost is the sum of grid[i][j] over every cell visited, including the start and end cells.

A turn occurs at a cell (i, j) when the path enters (i, j) from direction d_in and leaves (i, j) in direction d_out, with d_in != d_out. At that turn, let prev be the cell before (i, j) and next be the cell after (i, j). The turn xor is grid[prev] XOR grid[next], and its parity is turn_xor & 1. The path is valid only if every turn parity is present in allowed.

Return the minimum valid path cost as an integer, or None if no valid path exists. An empty grid returns None. A 1 by 1 grid returns grid[0][0].

Input size limits: 1 <= n, m <= 220. Grid values are nonnegative integers. A solution must handle the largest sizes in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
allowed = [1]
Returns 7.
The path (0, 0) -> (0, 1) -> (1, 1) costs 1 + 2 + 4 = 7. Its turn is at (0, 1), with prev value 1 and next value 4, so turn_xor = 1 XOR 4 = 5 and parity 1, which is allowed. The other path costs 8.
'''

ENTRY = "minimum_path_with_turn_xor_parity"


def brute(grid, allowed):
    if not grid:
        return None
    n = len(grid)
    m = len(grid[0]) if n else 0
    if m == 0:
        return None

    downs = n - 1
    rights = m - 1
    total = downs + rights
    best = None

    for down_positions in itertools.combinations(range(total), downs):
        down_set = set(down_positions)
        dirs = ['D' if i in down_set else 'R' for i in range(total)]

        i = j = 0
        cost = grid[0][0]
        dir_in = None
        ok = True

        for d in dirs:
            if d == 'R':
                ni, nj = i, j + 1
            else:
                ni, nj = i + 1, j

            if dir_in is not None and d != dir_in:
                if dir_in == 'R':
                    prev = (i, j - 1)
                else:
                    prev = (i - 1, j)
                next_cell = (ni, nj)
                turn_xor = grid[prev[0]][prev[1]] ^ grid[next_cell[0]][next_cell[1]]
                if (turn_xor & 1) not in allowed:
                    ok = False
                    break

            cost += grid[ni][nj]
            dir_in = d
            i, j = ni, nj

        if ok and (best is None or cost < best):
            best = cost

    return best


def gen_small(rng):
    return [
        ([], [0, 1]),
        ([[7]], [0, 1]),
        ([[0]], []),
        ([[1, 2, 3]], [0, 1]),
        ([[1], [2], [3]], [0, 1]),
        ([[1, 2], [3, 4]], [1]),
        ([[1, 2], [3, 4]], [0]),
        ([[1, 2], [3, 4]], [0, 1]),
        ([[0, 0], [0, 0]], [0, 1]),
        ([[5, 0], [0, 5]], [0]),
        ([[5, 0], [0, 5]], [1]),
        ([[1, 1], [1, 1]], [0]),
        ([[2, 0], [0, 2]], [1]),
        ([[1, 2, 3], [4, 5, 6]], [0, 1]),
        ([[1, 2, 3], [4, 5, 6]], [0]),
        ([[1, 2, 3, 4], [5, 6, 7, 8]], [0, 1]),
        ([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], [0, 1]),
        ([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12]], [0, 1]),
        ([[1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12, 13, 14]], [0, 1]),
        ([[1, 2, 3, 4, 5, 6, 7, 8], [9, 10, 11, 12, 13, 14, 15, 16]], [0, 1]),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9], [10, 11, 12, 13, 14, 15, 16, 17, 18]], [0, 1]),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]], [0, 1]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [0, 1]),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [0]),
        ([[0, 1, 0], [1, 0, 1], [0, 1, 0]], [0, 1]),
        ([[8, 8, 8], [8, 8, 8]], [0, 1]),
        ([[0, 0, 0, 0], [0, 0, 0, 0]], [0, 1]),
        ([[10, 20, 30], [40, 50, 60], [70, 80, 90]], [0, 1]),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [0, 1]),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]], [1]),
    ]


def gen_large(rng):
    cases = []
    for allowed in ([0, 1], [0], [1]):
        n = m = 220
        grid = [[rng.randint(0, 10 ** 9) for _ in range(m)] for _ in range(n)]
        cases.append((grid, allowed))
    return cases
