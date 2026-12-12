SPEC = '''
count_grid_paths_with_bounded_xor_runs(rows, cols, max_runs)

Count monotone paths from the origin (0, 0) to the destination (rows, cols) on a grid of vertices (i, j), where 0 <= i <= rows and 0 <= j <= cols.

A path starts at (0, 0), ends at (rows, cols), and uses only two move types:
- right: (i, j) -> (i, j + 1)
- down: (i, j) -> (i + 1, j)

For every visited vertex v = (i, j), compute its parity p(v) = (i + j) mod 2, equivalently the XOR of the row parity and column parity. The coordinate parity sequence of a path is the list p(v_0), p(v_1), ..., p(v_L), where v_0, ..., v_L are the vertices visited in path order.

A run is a maximal consecutive block of equal parities in this sequence. The number of runs is 1 plus the number of positions k >= 1 where p(v_k) != p(v_{k-1}).

Return the number of monotone paths whose coordinate parity sequence has at most max_runs runs.

Rules:
- rows and cols are nonnegative integers.
- max_runs is a nonnegative integer.
- A path always visits at least one vertex, so its number of runs is at least 1.
- For rows = 0 and cols = 0, there is exactly one path, with sequence [0] and 1 run.
- Return an integer count.

Input size limits:
- 0 <= rows <= 800
- 0 <= cols <= 800
- 0 <= max_runs <= 5
- The solution must handle the largest sizes in about one second.

Worked example:
count_grid_paths_with_bounded_xor_runs(1, 1, 3) == 2

Both paths from (0, 0) to (1, 1) visit vertices with parities 0, 1, 0, so each has 3 runs and is counted.
'''

ENTRY = "count_grid_paths_with_bounded_xor_runs"

def brute(rows, cols, max_runs):
    if max_runs < 1:
        return 0

    def parity(i, j):
        return (i + j) & 1

    def runs_from_sequence(seq):
        runs = 1
        for a, b in zip(seq, seq[1:]):
            if a != b:
                runs += 1
        return runs

    def dfs(i, j, seq):
        if i == rows and j == cols:
            return 1 if runs_from_sequence(seq) <= max_runs else 0
        total = 0
        if j + 1 <= cols:
            total += dfs(i, j + 1, seq + [parity(i, j + 1)])
        if i + 1 <= rows:
            total += dfs(i + 1, j, seq + [parity(i + 1, j)])
        return total

    return dfs(0, 0, [parity(0, 0)])

def gen_small(rng):
    return [
        (0, 0, 0),
        (0, 0, 1),
        (0, 0, 2),
        (1, 0, 0),
        (1, 0, 1),
        (1, 0, 2),
        (1, 0, 3),
        (0, 1, 0),
        (0, 1, 1),
        (0, 1, 2),
        (0, 1, 3),
        (1, 1, 0),
        (1, 1, 1),
        (1, 1, 2),
        (1, 1, 3),
        (1, 1, 4),
        (2, 0, 0),
        (2, 0, 1),
        (2, 0, 2),
        (2, 0, 3),
        (2, 0, 4),
        (0, 2, 0),
        (0, 2, 1),
        (0, 2, 2),
        (0, 2, 3),
        (0, 2, 4),
        (2, 1, 0),
        (2, 1, 1),
        (2, 1, 2),
        (2, 1, 3),
        (2, 1, 4),
        (2, 1, 5),
        (1, 2, 0),
        (1, 2, 1),
        (1, 2, 2),
        (1, 2, 3),
        (1, 2, 4),
        (1, 2, 5),
        (2, 2, 0),
        (2, 2, 1),
        (2, 2, 2),
        (2, 2, 3),
        (2, 2, 4),
        (2, 2, 5),
        (2, 2, 6),
        (3, 1, 0),
        (3, 1, 1),
        (3, 1, 2),
        (3, 1, 3),
        (3, 1, 4),
        (3, 1, 5),
        (3, 1, 6),
        (1, 3, 0),
        (1, 3, 1),
        (1, 3, 2),
        (1, 3, 3),
        (1, 3, 4),
        (1, 3, 5),
        (1, 3, 6),
        (2, 3, 0),
        (2, 3, 1),
        (2, 3, 2),
        (2, 3, 3),
        (2, 3, 4),
        (2, 3, 5),
        (2, 3, 6),
        (3, 2, 0),
        (3, 2, 1),
        (3, 2, 2),
        (3, 2, 3),
        (3, 2, 4),
        (3, 2, 5),
        (3, 2, 6),
        (3, 3, 0),
        (3, 3, 1),
        (3, 3, 2),
        (3, 3, 3),
        (3, 3, 4),
        (3, 3, 5),
        (3, 3, 6),
        (3, 3, 7),
        (3, 3, 8),
    ]

def gen_large(rng):
    return [
        (800, 800, 5),
        (800, 650, 3),
        (700, 750, 5),
    ]
