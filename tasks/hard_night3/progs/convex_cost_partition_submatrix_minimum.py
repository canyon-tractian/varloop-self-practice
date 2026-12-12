import random
import itertools

SPEC = '''
convex_cost_partition_submatrix_minimum(matrix, p, q)

Task: Given a square matrix of nonnegative integers, partition its rows into p nonempty contiguous blocks and its columns into q nonempty contiguous blocks. Let the row block sums be the sums of all entries in each row block across all columns, and let the column block sums be the sums of all entries in each column block across all rows. The cost is the sum of the squares of the row block sums plus the sum of the squares of the column block sums. Return the minimum possible cost as an integer. If the inputs are invalid, return None.

Input rules: matrix is a list of n lists, each of length n, with nonnegative integer entries. For n = 0, p and q must both be 0. Otherwise 1 <= p <= n and 1 <= q <= n.

Input size limits: 0 <= n <= 150, and for n > 0, 1 <= p, q <= 6. A correct solution must handle n = 150 with p = q = 6 in about a second.

Worked example: matrix = [[1, 2], [3, 4]], p = 2, q = 2. Row block sums are 3 and 7; column block sums are 4 and 6. Cost = 3^2 + 7^2 + 4^2 + 6^2 = 9 + 49 + 16 + 36 = 110. Return 110.
'''

ENTRY = "convex_cost_partition_submatrix_minimum"


def brute(matrix, p, q):
    n = len(matrix)
    if n == 0:
        return 0 if p == 0 and q == 0 else None
    if p < 1 or q < 1 or p > n or q > n:
        return None

    def blocks_from_cuts(cuts):
        starts = [0] + list(cuts)
        ends = list(cuts) + [n]
        return list(zip(starts, ends))

    row_cut_options = [()] if p == 1 else list(itertools.combinations(range(1, n), p - 1))
    col_cut_options = [()] if q == 1 else list(itertools.combinations(range(1, n), q - 1))

    best = None
    for row_cuts in row_cut_options:
        row_blocks = blocks_from_cuts(row_cuts)
        row_sums = []
        for i, j in row_blocks:
            s = 0
            for r in range(i, j):
                row = matrix[r]
                for v in row:
                    s += v
            row_sums.append(s)
        for col_cuts in col_cut_options:
            col_blocks = blocks_from_cuts(col_cuts)
            col_sums = []
            for i, j in col_blocks:
                s = 0
                for r in range(n):
                    row = matrix[r]
                    for c in range(i, j):
                        s += row[c]
                col_sums.append(s)
            cost = sum(x * x for x in row_sums) + sum(x * x for x in col_sums)
            if best is None or cost < best:
                best = cost
    return best


def gen_small(rng):
    tuples = [
        ([], 0, 0),
        ([[7]], 1, 1),
        ([[1, 2], [3, 4]], 1, 1),
        ([[1, 2], [3, 4]], 2, 2),
        ([[5, 1], [2, 8]], 2, 1),
        ([[1, 2, 3], [4, 5, 6]], 1, 3),
        ([[1, 2, 3], [4, 5, 6]], 2, 2),
        ([[2, 2], [2, 2]], 2, 2),
        ([[10, 0], [0, 10]], 2, 2),
        ([[1, 1], [1, 1]], 2, 2),
        ([[3, 1, 2], [1, 4, 1], [2, 1, 3]], 3, 3),
        ([[1, 2, 3, 4], [5, 6, 7, 8]], 1, 2),
        ([[1, 2, 3, 4], [5, 6, 7, 8]], 2, 1),
        ([[9, 9, 9], [1, 1, 1]], 2, 3),
        ([[4, 1, 1], [1, 4, 1], [1, 1, 4]], 3, 1),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3, 3),
        ([[6, 6], [6, 6]], 2, 2),
        ([[1, 2], [3, 4], [5, 6]], 3, 2),
        ([[7, 8, 9], [1, 2, 3]], 2, 3),
        ([[2, 4, 6], [8, 10, 12]], 2, 2),
        ([[3, 3, 3], [3, 3, 3], [3, 3, 3]], 3, 3),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3, 3),
        ([[8, 1, 1], [1, 8, 1], [1, 1, 8]], 2, 2),
        ([[5, 0, 0], [0, 5, 0], [0, 0, 5]], 3, 2),
        ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], 3, 4),
        ([[4, 3, 2, 1], [1, 2, 3, 4]], 2, 4),
    ]
    for _ in range(15):
        n = rng.randint(1, 4)
        p = rng.randint(1, n)
        q = rng.randint(1, n)
        matrix = [[rng.randint(0, 9) for _ in range(n)] for _ in range(n)]
        tuples.append((matrix, p, q))
    return tuples


def gen_large(rng):
    tuples = []
    for p, q in ((5, 5), (6, 4), (6, 6)):
        n = 150
        matrix = [[rng.randint(0, 1000) for _ in range(n)] for _ in range(n)]
        tuples.append((matrix, p, q))
    return tuples
