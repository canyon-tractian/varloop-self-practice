import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
minimum_xor_path_budget_grid(grid, labels, B)

grid is a nonempty rectangular list of rows of nonnegative integer cell costs.
labels is a rectangular list of rows with the same dimensions as grid; each
label is a nonnegative integer.
B is a nonnegative integer.

A monotone path starts at grid[0][0], ends at grid[-1][-1], and moves only to
the cell to the right or the cell below. The path cost is the sum of the
grid costs of the cells it visits. The path label xor is the bitwise xor of
the labels of the cells it visits. The path is valid when the number of set
bits in that xor is at most B.

Return the minimum path cost over all valid monotone paths. Return -1 when
no valid monotone path exists.

Input limits: grid has at most 30 rows and 30 columns; cell costs are between
0 and 1000000; labels are between 0 and 4095; B is between 0 and 12.
A solution must handle the largest inputs in about one second.

Worked example:
grid = [[1, 2], [3, 4]]
labels = [[1, 1], [1, 1]]
B = 1
The path top-left -> top-right -> bottom-right has cost 1 + 2 + 4 = 7 and
label xor 1 xor 1 xor 1 = 1, which has one set bit. The other path has cost
8 and label xor 1. Return 7.
'''

ENTRY = "minimum_xor_path_budget_grid"


def brute(grid, labels, B):
    if not grid or not grid[0]:
        return -1
    n = len(grid)
    m = len(grid[0])
    for row in grid:
        if len(row) != m:
            return -1
    for row in labels:
        if len(row) != m:
            return -1

    best = None

    def popcount(x):
        return bin(x).count("1")

    def dfs(i, j, cost, xor):
        nonlocal best
        if i == n - 1 and j == m - 1:
            if popcount(xor) <= B:
                if best is None or cost < best:
                    best = cost
            return
        if j + 1 < m:
            dfs(i, j + 1, cost + grid[i][j + 1], xor ^ labels[i][j + 1])
        if i + 1 < n:
            dfs(i + 1, j, cost + grid[i + 1][j], xor ^ labels[i + 1][j])

    dfs(0, 0, grid[0][0], labels[0][0])
    return -1 if best is None else best


def gen_small(rng):
    fixed = [
        ([], [], 0),
        ([[5]], [[0]], 0),
        ([[5]], [[1]], 0),
        ([[5]], [[1]], 1),
        ([[2, 3]], [[1, 1]], 0),
        ([[2, 3]], [[1, 2]], 1),
        ([[2, 3]], [[1, 2]], 2),
        ([[4], [6]], [[3], [5]], 2),
        ([[4], [6]], [[3], [5]], 1),
        ([[1, 1], [1, 1]], [[0, 0], [0, 0]], 0),
        ([[1, 2], [3, 4]], [[1, 1], [1, 1]], 1),
        ([[1, 2], [3, 4]], [[1, 1], [1, 1]], 0),
        ([[5, 1], [1, 5]], [[7, 7], [7, 7]], 3),
        ([[1, 1, 1]], [[8, 8, 8]], 1),
        ([[1, 1, 1]], [[8, 8, 8]], 0),
        ([[2], [2], [2]], [[9], [9], [9]], 1),
        ([[2], [2], [2]], [[9], [9], [9]], 2),
        ([[10, 1], [1, 10]], [[0, 15], [15, 0]], 4),
        ([[10, 1], [1, 10]], [[0, 15], [15, 0]], 3),
        ([[1, 1], [1, 1]], [[0, 0], [0, 0]], 10),
        ([[1, 1], [1, 1]], [[4095, 4095], [4095, 4095]], 12),
        ([[1, 1], [1, 1]], [[4095, 4095], [4095, 4095]], 11),
    ]
    out = list(fixed)
    for _ in range(8):
        n = rng.randint(1, 3)
        m = rng.randint(1, 3)
        grid = [[rng.randint(0, 20) for _ in range(m)] for _ in range(n)]
        labels = [[rng.randint(0, 15) for _ in range(m)] for _ in range(n)]
        B = rng.randint(0, 4)
        out.append((grid, labels, B))
    return out


def gen_large(rng):
    out = []
    for B in (3, 4, 5):
        n = 30
        m = 30
        grid = [[rng.randint(1, 9) for _ in range(m)] for _ in range(n)]
        labels = [[rng.randint(0, 4095) for _ in range(m)] for _ in range(n)]
        out.append((grid, labels, B))
    return out
