SPEC = '''
Given a positive integer grid size m by n and one forbidden cell, return the number of monotone paths from the upper-left cell to the lower-right cell.

Signature: count_lattice_paths_avoiding_one_cell(m, n, forbidden)

Rules:
- Cells are indexed from 0 to m - 1 vertically and 0 to n - 1 horizontally.
- The start cell is (0, 0) and the target cell is (m - 1, n - 1).
- A path is a sequence of cells starting at (0, 0) and ending at (m - 1, n - 1).
- Each step moves exactly one cell to the right, increasing the column by 1, or exactly one cell down, increasing the row by 1.
- The forbidden cell is given as a tuple (r, c). A valid path may not visit the forbidden cell.
- If the forbidden cell is the start cell or the target cell, return 0.
- Return the exact integer number of valid paths. The answer can be very large.

Input size limits:
- 1 <= m, n <= 300.
- forbidden is a valid tuple (r, c) with 0 <= r < m and 0 <= c < n.
- The solution must handle the largest allowed sizes, including m = n = 300, in about a second.

Worked example:
- count_lattice_paths_avoiding_one_cell(3, 3, (1, 1)) returns 2.
- The valid paths are RRDD and DDRR.
'''

ENTRY = "count_lattice_paths_avoiding_one_cell"

def brute(m, n, forbidden):
    fr, fc = forbidden
    start = (0, 0)
    end = (m - 1, n - 1)
    if (fr, fc) == start or (fr, fc) == end:
        return 0
    count = 0
    stack = [[start]]
    while stack:
        path = stack.pop()
        r, c = path[-1]
        if (r, c) == end:
            count += 1
            continue
        if c + 1 < n and (r, c + 1) != (fr, fc):
            stack.append(path + [(r, c + 1)])
        if r + 1 < m and (r + 1, c) != (fr, fc):
            stack.append(path + [(r + 1, c)])
    return count

def gen_small(rng):
    return [
        (1, 1, (0, 0)),
        (1, 2, (0, 0)),
        (1, 2, (0, 1)),
        (2, 1, (0, 0)),
        (2, 1, (1, 0)),
        (1, 3, (0, 1)),
        (1, 3, (0, 2)),
        (3, 1, (1, 0)),
        (3, 1, (2, 0)),
        (2, 2, (0, 1)),
        (2, 2, (1, 0)),
        (2, 2, (0, 0)),
        (2, 2, (1, 1)),
        (2, 3, (0, 1)),
        (2, 3, (1, 1)),
        (2, 3, (1, 2)),
        (3, 2, (1, 0)),
        (3, 2, (1, 1)),
        (3, 2, (2, 1)),
        (3, 3, (1, 1)),
        (3, 3, (0, 2)),
        (3, 3, (2, 0)),
        (3, 3, (2, 2)),
        (4, 2, (1, 1)),
        (4, 2, (2, 0)),
        (4, 2, (3, 1)),
        (2, 4, (1, 2)),
        (2, 4, (0, 3)),
        (2, 4, (1, 3)),
        (4, 4, (2, 2)),
        (5, 2, (2, 1)),
        (2, 5, (1, 3)),
    ]

def gen_large(rng):
    return [
        (300, 300, (150, 150)),
        (300, 300, (120, 180)),
        (300, 300, (299, 0)),
    ]
