import random

SPEC = r'''
bitmask_dp_cold_game_outcome(n, blocked)

There are n cells numbered 0 through n - 1. Some cells are blocked and can never be chosen. A move consists of choosing an unchosen, unblocked cell i. After that move, cell i and every cell j with abs(i - j) <= 1 are removed from play. The player who cannot make a move loses.

Return exactly the string "first" if the player to move wins, otherwise return exactly the string "second".

Input limits: 0 <= n <= 20. blocked is a list of distinct integers in the range [0, n). The solution must handle the largest sizes in about a second.

Worked example: bitmask_dp_cold_game_outcome(3, []) returns "first", because the first player chooses cell 1, which removes cells 0, 1, and 2, leaving the second player with no move.
'''

ENTRY = "bitmask_dp_cold_game_outcome"


def brute(n, blocked):
    blocked_mask = 0
    for i in blocked:
        blocked_mask |= (1 << i)
    start = ((1 << n) - 1) & ~blocked_mask

    def cells(state):
        s = state
        while s:
            i = (s & -s).bit_length() - 1
            yield i
            s ^= (1 << i)

    def rec(state):
        for i in cells(state):
            remove = 0
            for j in range(max(0, i - 1), min(n, i + 2)):
                remove |= (1 << j)
            nxt = state & ~remove
            if not rec(nxt):
                return True
        return False

    return "first" if rec(start) else "second"


def gen_small(rng):
    return [
        (0, []),
        (1, []),
        (1, [0]),
        (2, []),
        (2, [0]),
        (2, [1]),
        (2, [0, 1]),
        (3, []),
        (3, [1]),
        (3, [0, 2]),
        (3, [0, 1, 2]),
        (4, []),
        (4, [1, 2]),
        (4, [0, 3]),
        (4, [0, 1, 2, 3]),
        (5, []),
        (5, [2]),
        (5, [0, 4]),
        (5, [1, 3]),
        (5, [0, 1, 2, 3, 4]),
        (6, []),
        (6, [2, 3]),
        (6, [0, 5]),
        (6, [1, 4]),
        (7, []),
        (7, [3]),
        (8, []),
    ]


def gen_large(rng):
    out = []
    for k in (0, 2, 5):
        n = 20
        blocked = sorted(rng.sample(range(n), k))
        out.append((n, blocked))
    return out
