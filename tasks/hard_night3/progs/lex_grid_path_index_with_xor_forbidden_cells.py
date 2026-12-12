import itertools

SPEC = '''
lex_grid_path_index_with_xor_forbidden_cells(rows, cols, xor_value, target)

Compute the zero-based lexicographic rank of a monotone grid path after excluding xor-labeled forbidden cells.

Grid: rows x cols cells, zero-based coordinates (r, c), with 0 <= r < rows and 0 <= c < cols.
A path starts at (0, 0), ends at (rows - 1, cols - 1), and moves only one step down ('D') or one step right ('R').
The path is represented as a string of length rows + cols - 2 containing exactly rows - 1 'D' moves and cols - 1 'R' moves.
Lexicographic order compares these strings with 'D' before 'R'.

Forbidden cells: a cell (r, c) is forbidden iff (r xor c) == xor_value. A path is valid iff it visits no forbidden cell, including the start and end cells.
The rank is the zero-based index of target among all valid path strings in lexicographic order.

Return value:
- If target is not a valid move string for the grid, or if it visits a forbidden cell, return -1.
- Otherwise return its zero-based lexicographic rank among valid paths.

Input limits: rows and cols are integers from 1 to 16 inclusive. xor_value is an integer from 0 to 255. target is a string over {'D', 'R'}. The solution must handle the largest sizes in about one second.

Worked example:
lex_grid_path_index_with_xor_forbidden_cells(2, 3, 2, "RDR")
returns 1.
Reason: the valid paths are "DRR" and "RDR"; "RRD" visits forbidden cell (0, 2). In lexicographic order with 'D' before 'R', "DRR" has rank 0 and "RDR" has rank 1.
'''

ENTRY = "lex_grid_path_index_with_xor_forbidden_cells"

def brute(rows, cols, xor_value, target):
    length = rows + cols - 2
    if not isinstance(target, str) or len(target) != length:
        return -1
    if any(ch not in "DR" for ch in target):
        return -1
    if target.count("D") != rows - 1 or target.count("R") != cols - 1:
        return -1

    def forbidden(r, c):
        return (r ^ c) == xor_value

    def valid_path(path):
        r = 0
        c = 0
        if forbidden(r, c):
            return False
        for ch in path:
            if ch == "D":
                r += 1
            else:
                c += 1
            if forbidden(r, c):
                return False
        return True

    valid = []
    for d_positions in itertools.combinations(range(length), rows - 1):
        chars = ["R"] * length
        for pos in d_positions:
            chars[pos] = "D"
        path = "".join(chars)
        if valid_path(path):
            valid.append(path)
    valid.sort()
    try:
        return valid.index(target)
    except ValueError:
        return -1

def gen_small(rng):
    cases = [
        (1, 1, 0, ""),
        (1, 1, 1, ""),
        (1, 2, 255, "R"),
        (2, 1, 255, "D"),
        (2, 2, 255, "DR"),
        (2, 2, 255, "RD"),
        (2, 2, 0, "DR"),
        (2, 2, 255, "RR"),
        (2, 2, 255, "DD"),
        (2, 3, 2, "DRR"),
        (2, 3, 2, "RDR"),
        (2, 3, 2, "RRD"),
        (3, 2, 255, "DDR"),
        (3, 2, 255, "DRD"),
        (3, 2, 255, "RDD"),
        (3, 3, 255, "DRDR"),
    ]
    for _ in range(20):
        rows = rng.randint(1, 3)
        cols = rng.randint(1, 3)
        xor_value = rng.randint(0, 3)
        moves = ["D"] * (rows - 1) + ["R"] * (cols - 1)
        rng.shuffle(moves)
        cases.append((rows, cols, xor_value, "".join(moves)))
    return cases

def gen_large(rng):
    targets = [
        "D" * 15 + "R" * 15,
        "R" * 15 + "D" * 15,
        "DR" * 15,
    ]
    return [(16, 16, 255, target) for target in targets]
