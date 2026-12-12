import random

SPEC = '''
count_monotone_paths_with_xor_bound(grid, bound, parity) -> int

Count monotone lattice paths from the top-left cell to the bottom-right cell of a nonempty rectangular grid. A path moves only one cell to the right or one cell down. The visited cells include both the start and the end.

Let x be the bitwise xor of the labels of all visited cells. Let odd be the number of visited cells whose label is odd. Return the number of paths such that:
- x < bound, and
- odd % 2 == parity, where parity is 0 for even and 1 for odd.

Input rules:
- grid is a nonempty list of nonempty lists of integers.
- All rows have the same length.
- Labels are integers from 0 to 255 inclusive.
- bound is an integer from 0 to 256 inclusive.
- parity is either 0 or 1.
- The largest allowed size is 80 by 80.
- The solution must handle the largest sizes in about one second.

Worked example:
count_monotone_paths_with_xor_bound([[1, 0], [0, 0]], 2, 1) == 2
Both monotone paths visit labels 1, 0, 0; x = 1 < 2 and odd = 1, so both paths are counted.
'''

ENTRY = "count_monotone_paths_with_xor_bound"


def brute(grid, bound, parity):
    if not grid or not grid[0]:
        return 0
    n = len(grid)
    m = len(grid[0])
    total = 0

    def rec(i, j, x, odd):
        nonlocal total
        label = grid[i][j]
        x ^= label
        odd += 1 if (label & 1) else 0
        if i == n - 1 and j == m - 1:
            if x < bound and (odd % 2) == parity:
                total += 1
            return
        if i + 1 < n:
            rec(i + 1, j, x, odd)
        if j + 1 < m:
            rec(i, j + 1, x, odd)

    rec(0, 0, 0, 0)
    return total


def gen_small(rng):
    tuples = [
        ([], 0, 0),
        ([[]], 5, 0),
        ([[0]], 1, 0),
        ([[1]], 2, 1),
        ([[1]], 1, 1),
        ([[2]], 3, 0),
        ([[2]], 2, 0),
        ([[255]], 256, 1),
        ([[255]], 256, 0),
        ([[0, 0]], 1, 0),
        ([[0], [0]], 1, 0),
        ([[1, 1]], 2, 0),
        ([[1, 1]], 2, 1),
        ([[1, 1]], 1, 0),
        ([[1, 1], [1, 1]], 2, 1),
        ([[1, 1], [1, 1]], 2, 0),
        ([[1, 0], [0, 0]], 2, 1),
        ([[1, 0], [0, 0]], 1, 1),
        ([[1, 2], [3, 4]], 3, 0),
        ([[5, 6], [7, 8]], 10, 1),
        ([[7, 8, 9], [10, 11, 12]], 20, 0),
        ([[0, 1, 2], [3, 4, 5], [6, 7, 8]], 9, 1),
    ]
    for _ in range(18):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 7) for _ in range(m)] for _ in range(n)]
        bound = rng.randint(0, 8)
        parity = rng.randint(0, 1)
        tuples.append((grid, bound, parity))
    return tuples


def gen_large(rng):
    tuples = []
    for bound, parity in [(128, 0), (256, 1), (64, 0)]:
        grid = [[rng.randint(0, 255) for _ in range(80)] for _ in range(80)]
        tuples.append((grid, bound, parity))
    return tuples
