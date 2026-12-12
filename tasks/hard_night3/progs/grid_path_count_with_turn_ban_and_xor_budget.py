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
grid_path_count_with_turn_ban_and_xor_budget(start, target, banned_turns, xor_budget)

Count monotone lattice paths from `start` to `target` on a grid.

Rules:
- `start` and `target` are integer pairs `(row, col)` with `0 <= row, col <= 249`.
- `start <= target` componentwise.
- A path moves only one cell to the right (`R`, `(0, 1)`) or one cell down (`D`, `(1, 0)`).
- The path visits `start`, intermediate cells, and `target`.
- For cell `(i, j)`, define its parity value as `p(i, j) = ((i % 2) << 1) | (j % 2)`, an integer in `0..3`.
- For a path, compute `xor_value = XOR of p(cell) over all visited cells`, including `start` and `target`.
- The path is valid only if `xor_value <= xor_budget`.
- `xor_budget` is an integer in `0..3`.
- A turn occurs when consecutive moves differ. The two possible turn types are `"R->D"` and `"D->R"`.
- If a turn type is present in `banned_turns`, the path is invalid.
- `banned_turns` is a list of strings, each either `"R->D"` or `"D->R"`.
- Return the number of valid paths as a Python integer.

Input size limits:
- Coordinates are at most `249`.
- The largest grids are about `250 x 250`.
- `xor_budget` is at most `3`.
- A correct solution must handle the largest allowed inputs in about one second.

Worked example:
`grid_path_count_with_turn_ban_and_xor_budget((0, 0), (1, 1), [], 3)`
- Path `R` then `D` visits `(0, 0), (0, 1), (1, 1)` with parities `0, 1, 3`, so `xor_value = 0 ^ 1 ^ 3 = 2`.
- Path `D` then `R` visits `(0, 0), (1, 0), (1, 1)` with parities `0, 2, 3`, so `xor_value = 0 ^ 2 ^ 3 = 1`.
- Neither turn is banned and both xor values are at most `3`.
- Return `2`.
'''

ENTRY = "grid_path_count_with_turn_ban_and_xor_budget"

def brute(start, target, banned_turns, xor_budget):
    banned = set(banned_turns)

    def parity(cell):
        i, j = cell
        return (((i % 2) << 1) | (j % 2))

    count = 0

    def rec(cell, prev_dir, xor_acc):
        nonlocal count
        if cell == target:
            if xor_acc <= xor_budget:
                count += 1
            return
        r, c = cell
        for d, dr, dc in (("R", 0, 1), ("D", 1, 0)):
            nr, nc = r + dr, c + dc
            if nr > target[0] or nc > target[1]:
                continue
            if prev_dir is not None and d != prev_dir:
                turn = prev_dir + "->" + d
                if turn in banned:
                    continue
            rec((nr, nc), d, xor_acc ^ parity((nr, nc)))

    rec(start, None, parity(start))
    return count

def gen_small(rng):
    return [
        ((0, 0), (0, 0), [], 0),
        ((0, 0), (0, 0), ["R->D", "D->R"], 3),
        ((0, 0), (1, 1), [], 3),
        ((0, 0), (1, 1), ["R->D"], 3),
        ((0, 0), (1, 1), ["D->R"], 3),
        ((0, 0), (1, 1), ["R->D", "D->R"], 3),
        ((0, 0), (1, 1), [], 1),
        ((0, 0), (1, 1), [], 2),
        ((0, 0), (2, 0), [], 0),
        ((0, 0), (2, 0), [], 2),
        ((0, 0), (0, 2), [], 0),
        ((0, 0), (0, 2), [], 1),
        ((0, 0), (2, 2), [], 3),
        ((0, 0), (2, 2), ["R->D"], 3),
        ((0, 0), (2, 2), ["D->R"], 3),
        ((0, 0), (2, 2), ["R->D", "D->R"], 3),
        ((1, 1), (2, 2), [], 3),
        ((1, 1), (3, 3), [], 3),
        ((0, 0), (3, 1), [], 3),
        ((0, 0), (1, 3), [], 3),
        ((2, 3), (4, 5), [], 3),
        ((0, 0), (3, 3), ["R->D"], 2),
        ((0, 0), (3, 3), ["D->R"], 1),
        ((0, 0), (4, 2), [], 0),
        ((0, 0), (2, 4), [], 3),
        ((1, 2), (3, 4), ["R->D", "D->R"], 3),
        ((0, 0), (5, 1), [], 3),
        ((0, 0), (1, 5), [], 3),
    ]

def gen_large(rng):
    return [
        ((0, 0), (249, 249), ["R->D"], 2),
        ((10, 20), (160, 180), ["D->R"], 1),
        ((0, 0), (200, 200), [], 3),
    ]
