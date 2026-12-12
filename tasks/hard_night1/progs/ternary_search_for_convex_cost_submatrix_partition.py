import random

SPEC = '''
ternary_search_for_convex_cost_submatrix_partition(matrix)

matrix is a rectangular list of lists of integers. Rows are 0-based from top to bottom and columns are 0-based from left to right.

A block is an inclusive axis-aligned rectangle (r1, c1, r2, c2), with 0 <= r1 <= r2 < m and 0 <= c1 <= c2 < n. A block is monotone when every cell is <= the cell immediately to its right and <= the cell immediately below it. The cost of a block is the maximum entry in that block.

Partition the whole matrix into disjoint blocks that cover every cell exactly once. Every block must be monotone. Among all valid partitions, prefer fewer blocks; if several partitions have the same number of blocks, prefer the smaller sum of block costs; if still tied, prefer the lexicographically smallest list of blocks. Blocks are compared as tuples (r1, c1, r2, c2), and the block list is sorted by that tuple before comparison.

Return a tuple (block_count, blocks), where blocks is the lexicographically minimal list of blocks for the chosen partition.

Input limits: 0 <= m, n <= 24; entries are integers in [0, 10^9]. A solution must handle the largest sizes in about one second.

Worked example:
matrix = [[1, 3], [2, 2]]
The whole matrix is not monotone. The minimum is 2 blocks: the top row (0, 0, 0, 1) with cost 3 and the bottom row (1, 0, 1, 1) with cost 2. The sum of costs is 5. The returned value is (2, [(0, 0, 0, 1), (1, 0, 1, 1)]).
'''

ENTRY = "ternary_search_for_convex_cost_submatrix_partition"


def brute(matrix):
    if not matrix:
        return (0, [])
    m = len(matrix)
    n = len(matrix[0])

    def block_cost(block):
        r1, c1, r2, c2 = block
        return max(matrix[r][c] for r in range(r1, r2 + 1) for c in range(c1, c2 + 1))

    def is_monotone(block):
        r1, c1, r2, c2 = block
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                v = matrix[r][c]
                if c < c2 and matrix[r][c + 1] < v:
                    return False
                if r < r2 and matrix[r + 1][c] < v:
                    return False
        return True

    best = None

    def rec(remaining, blocks):
        nonlocal best
        if not remaining:
            bs = tuple(sorted(blocks))
            key = (len(bs), sum(block_cost(b) for b in bs), bs)
            if best is None or key < best:
                best = key
            return
        r, c = min(remaining)
        for r2 in range(r, m):
            for c2 in range(c, n):
                block = (r, c, r2, c2)
                cells = [(rr, cc) for rr in range(r, r2 + 1) for cc in range(c, c2 + 1)]
                if any(cell not in remaining for cell in cells):
                    continue
                if not is_monotone(block):
                    continue
                rec(remaining - set(cells), blocks + [block])

    rec({(r, c) for r in range(m) for c in range(n)}, [])
    return (best[0], list(best[2]))


def gen_small(rng):
    matrices = [
        [],
        [[0]],
        [[7]],
        [[1, 2]],
        [[2, 1]],
        [[4, 4]],
        [[1], [2]],
        [[2], [1]],
        [[3], [3]],
        [[1, 2], [2, 3]],
        [[1, 3], [2, 2]],
        [[1, 2], [3, 4]],
        [[4, 3], [2, 1]],
        [[2, 1], [2, 1]],
        [[1, 2], [2, 1]],
        [[2, 2], [1, 1]],
        [[1, 1], [1, 2]],
        [[1, 2, 3]],
        [[3, 2, 1]],
        [[1, 2, 2]],
        [[2, 1, 2]],
        [[1, 2, 3], [1, 2, 3]],
        [[1, 3, 2], [2, 2, 2]],
        [[5, 5, 5]],
        [[1, 2], [1, 2]],
        [[2, 3], [2, 3]],
        [[1, 1, 2], [1, 2, 2]],
        [[3, 1, 2]],
        [[2, 2, 1]],
        [[1, 2, 1]],
    ]
    return [(matrix,) for matrix in matrices]


def gen_large(rng):
    out = []
    for _ in range(3):
        base = rng.randint(0, 20)
        matrix = [[base + i * 100 + j for j in range(24)] for i in range(24)]
        out.append((matrix,))
    return out
