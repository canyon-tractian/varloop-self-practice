SPEC = '''
grid_monotone_path_avoid_turns(grid)

grid is a nonempty list of lists of integers 0 or 1, read top-to-bottom and left-to-right.
The path starts at cell (0, 0) and ends at cell (rows - 1, cols - 1), moving only right or down to an adjacent cell.

A turn is a cell where the incoming move and outgoing move differ. The type of a turn is the color of the cell at the turn.
Two turns are adjacent when their cells share an edge. A path is invalid if it contains two adjacent turns of the same type.
Return the number of valid paths as an integer.

Limits: 1 <= rows, cols <= 80. The solution must handle the largest sizes in about a second.

Worked example:
grid = [[0, 1, 0], [0, 1, 0]]
The three monotone paths are:
- R R D: valid
- R D R: invalid, because the two turn cells are (0, 1) and (1, 1), both color 1
- D R R: valid
Return 2.
'''

ENTRY = "grid_monotone_path_avoid_turns"

def brute(grid):
    R = len(grid)
    if R == 0:
        return 0
    C = len(grid[0])
    if C == 0:
        return 0

    count = 0
    cells = [(0, 0)]
    moves = []

    def rec(i, j):
        nonlocal count
        if i == R - 1 and j == C - 1:
            count += 1
            return
        for di, dj, ch in ((0, 1, 'R'), (1, 0, 'D')):
            ni, nj = i + di, j + dj
            if ni >= R or nj >= C:
                continue
            cells.append((ni, nj))
            moves.append(ch)
            ok = True
            if len(moves) >= 3:
                d1, d2, d3 = moves[-3], moves[-2], moves[-1]
                if d1 == d3 and d1 != d2:
                    p1 = cells[-3]
                    p2 = cells[-2]
                    if grid[p1[0]][p1[1]] == grid[p2[0]][p2[1]]:
                        ok = False
            if ok:
                rec(ni, nj)
            cells.pop()
            moves.pop()

    rec(0, 0)
    return count

def gen_small(rng):
    fixed = [
        [],
        [[]],
        [[0]],
        [[1]],
        [[0, 1]],
        [[0], [1]],
        [[0, 0], [0, 0]],
        [[1, 1], [1, 1]],
        [[0, 1], [1, 0]],
        [[1, 0], [0, 1]],
        [[0, 1, 0], [0, 1, 0]],
        [[0, 1, 0], [1, 0, 1]],
        [[1, 0, 1], [0, 1, 0]],
        [[0, 0, 0], [0, 0, 0]],
        [[1, 1, 1], [1, 1, 1]],
        [[0, 1, 1], [1, 0, 1], [1, 1, 0]],
        [[0, 1, 0], [1, 0, 1], [0, 1, 0]],
        [[0, 0, 1, 0], [1, 0, 0, 1], [0, 1, 0, 0], [1, 1, 0, 0]],
    ]
    tuples = [(g,) for g in fixed]
    while len(tuples) < 25:
        R = rng.randint(1, 4)
        C = rng.randint(1, 4)
        g = [[rng.randint(0, 1) for _ in range(C)] for _ in range(R)]
        tuples.append((g,))
    return tuples

def gen_large(rng):
    all_zero = [[0 for _ in range(80)] for _ in range(80)]
    all_one = [[1 for _ in range(80)] for _ in range(80)]
    random_grid = [[rng.randint(0, 1) for _ in range(80)] for _ in range(80)]
    return [(all_zero,), (all_one,), (random_grid,)]
