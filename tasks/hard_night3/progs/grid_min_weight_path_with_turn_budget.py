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
grid_min_weight_path_with_turn_budget(grid, start, finish, max_consecutive_turns)

grid is a rectangular list of lists of positive integers. start and finish are (row, col)
coordinates. A path moves only up, down, left, or right to an adjacent cell. The path may not
revisit a cell. The weight of a path is the sum of the weights of all cells visited after start,
including finish.

A turn is a change from one movement direction to a different movement direction. A left turn
from up goes to left, from right goes to up, from down goes to right, and from left goes to down.
A right turn is the opposite 90-degree turn. A 180-degree turn is not allowed. A run of
consecutive same-direction turns means a sequence of turns all of which are left turns, or all
of which are right turns. The parameter max_consecutive_turns is the maximum allowed length of
such a run. A straight move resets both run lengths to 0. A left turn increments the left-run
length and resets the right-run length; a right turn increments the right-run length and resets
the left-run length. If either run length exceeds max_consecutive_turns, the path is invalid.

Return the minimum possible path weight, or None if no valid path exists.

Input limits: grid up to 80 by 80, weights from 1 to 100, max_consecutive_turns from 0 to 4,
and start/finish are valid coordinates. The solution must handle the largest inputs in about
one second.

Worked example:
grid = [[1, 2], [3, 4]]
start = (0, 0)
finish = (1, 1)
max_consecutive_turns = 1
The valid paths have weights 6 (right then down) and 7 (down then right). The minimum is 6.
Return 6.
'''

ENTRY = "grid_min_weight_path_with_turn_budget"


def brute(grid, start, finish, max_consecutive_turns):
    if not grid:
        return None
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    if cols == 0:
        return None

    def valid_cell(cell):
        r, c = cell
        return 0 <= r < rows and 0 <= c < cols

    if not valid_cell(start) or not valid_cell(finish):
        return None
    if start == finish:
        return 0

    dirs = ((-1, 0), (0, 1), (1, 0), (0, -1))

    def left_dir(d):
        return (d - 1) % 4

    def right_dir(d):
        return (d + 1) % 4

    best = None
    visited = set([start])

    def dfs(r, c, d, left_run, right_run, weight):
        nonlocal best
        if (r, c) == finish:
            if best is None or weight < best:
                best = weight
            return
        for nd in range(4):
            nr = r + dirs[nd][0]
            nc = c + dirs[nd][1]
            if not valid_cell((nr, nc)):
                continue
            if (nr, nc) in visited:
                continue
            if d is None:
                new_left, new_right = 0, 0
            elif nd == d:
                new_left, new_right = 0, 0
            elif nd == left_dir(d):
                new_left, new_right = left_run + 1, 0
            elif nd == right_dir(d):
                new_left, new_right = 0, right_run + 1
            else:
                continue
            if new_left > max_consecutive_turns or new_right > max_consecutive_turns:
                continue
            visited.add((nr, nc))
            dfs(nr, nc, nd, new_left, new_right, weight + grid[nr][nc])
            visited.remove((nr, nc))

    dfs(start[0], start[1], None, 0, 0, 0)
    return best


def gen_small(rng):
    return [
        ([], (0, 0), (0, 0), 0),
        ([[5]], (0, 0), (0, 0), 0),
        ([[5]], (0, 0), (0, 0), 10),
        ([[1, 2, 3]], (0, 0), (0, 2), 0),
        ([[1, 2, 3]], (0, 0), (0, 2), 1),
        ([[1, 2, 3]], (0, 0), (0, 2), 2),
        ([[1], [2], [3]], (0, 0), (2, 0), 0),
        ([[1], [2], [3]], (0, 0), (2, 0), 1),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 0),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 1),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 2),
        ([[1, 2], [3, 4]], (0, 0), (1, 1), 10),
        ([[5, 1], [2, 9]], (0, 0), (1, 1), 0),
        ([[5, 1], [2, 9]], (0, 0), (1, 1), 1),
        ([[1, 2], [2, 1]], (0, 0), (1, 1), 1),
        ([[1, 1], [1, 1]], (0, 0), (1, 1), 1),
        ([[1, 2, 3], [4, 5, 6]], (0, 0), (1, 2), 0),
        ([[1, 2, 3], [4, 5, 6]], (0, 0), (1, 2), 1),
        ([[1, 2, 3], [4, 5, 6]], (0, 0), (1, 2), 2),
        ([[1, 2, 3], [4, 5, 6]], (0, 0), (1, 2), 3),
        ([[1, 2], [3, 4], [5, 6]], (0, 0), (2, 1), 1),
        ([[1, 2], [3, 4], [5, 6]], (0, 0), (2, 1), 2),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], (0, 0), (0, 2), 0),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], (0, 0), (2, 2), 0),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], (0, 0), (2, 2), 1),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], (0, 0), (2, 2), 2),
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], (0, 0), (1, 1), 1),
        ([[100, 1], [1, 100]], (0, 0), (1, 1), 1),
        ([[100, 100], [100, 1]], (0, 0), (1, 1), 1),
        ([[1, 2, 3, 4]], (0, 0), (0, 3), 0),
    ]


def gen_large(rng):
    tuples = []
    for _ in range(3):
        grid = [[rng.randint(1, 100) for _ in range(80)] for _ in range(80)]
        tuples.append((grid, (0, 0), (79, 79), 4))
    return tuples
