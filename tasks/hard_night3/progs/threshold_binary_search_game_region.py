```python
SPEC = '''
threshold_binary_search_game_region(a, budget, threshold) -> int

You are given a sorted list `a` of n positive integers, a nonnegative integer `budget`, and a nonnegative integer `threshold`.

Consider the prefix `P` of `a` consisting of values `x` with `x <= threshold`, preserving their original relative order. Players alternately claim the leftmost or the rightmost remaining element of `P`.

Let `xor_acc` start at `0`. For a claimed value `x`, the move is legal exactly when:
- `x` is even, equivalently the gcd of all claimed values remains at least `2`; and
- `xor_acc XOR x <= budget`.

After a legal move, `xor_acc` becomes `xor_acc XOR x`. The game ends when the player to move has no legal move. A player who cannot move loses.

Return the 0-based index in the original list `a` of a winning first move for the first player. If there are multiple winning first moves, any one is accepted. Return `-1` if the first player has no winning first move.

Input limits: `n` may be up to `3000`; values in `a` may be up to `10^9`; `budget` is at most `2`; `threshold` is at most `10^9`. The largest inputs must be handled in about a second.

Worked example:
`threshold_binary_search_game_region([2, 4, 6], 2, 6)` returns `0`.
Here `P = [2, 4, 6]`. The only legal first move is claiming `2` from the left, leaving `[4, 6]` with `xor_acc = 2`; from there no move is legal, so the first player wins by taking index `0`.
'''

ENTRY = "threshold_binary_search_game_region"

def brute(a, budget, threshold):
    indices = [i for i, x in enumerate(a) if x <= threshold]
    P = [a[i] for i in indices]

    def rec(l, r, xor_acc):
        if l > r:
            return False
        for pos in (l, r):
            x = P[pos]
            if x % 2 != 0:
                continue
            nx = xor_acc ^ x
            if nx > budget:
                continue
            if pos == l:
                nl, nr = l + 1, r
            else:
                nl, nr = l, r - 1
            if not rec(nl, nr, nx):
                return True
        return False

    if not rec(0, len(P) - 1, 0):
        return -1

    if len(P) == 1:
        candidates = [0]
    else:
        candidates = [0, len(P) - 1]

    for pos in candidates:
        x = P[pos]
        if x % 2 != 0:
            continue
        nx = x
        if nx > budget:
            continue
        if pos == 0:
            nl, nr = 1, len(P) - 1
        else:
            nl, nr = 0, len(P) - 2
        if not rec(nl, nr, nx):
            return indices[pos]
    return -1

def gen_small(rng):
    cases = [
        ([], 0, 0),
        ([], 5, 10),
        ([1], 0, 1),
        ([2], 0, 2),
        ([2], 1, 2),
        ([4], 3, 4),
        ([2, 4], 0, 4),
        ([2, 4], 1, 4),
        ([2, 2, 4], 1, 4),
        ([2, 6, 10], 3, 10),
        ([2, 4, 6, 8], 1, 8),
        ([2, 4, 6, 8], 2, 8),
        ([2, 4, 6, 8], 3, 8),
        ([2, 4, 6, 8], 4, 8),
        ([2, 4, 6, 8], 5, 8),
        ([2, 4, 6, 8], 6, 8),
        ([2, 4, 6, 8], 7, 8),
        ([2, 4, 6, 8], 8, 8),
        ([2, 4, 6, 8], 9, 8),
        ([2, 4, 6, 8], 10, 8),
        ([2, 4, 6, 8], 1, 4),
        ([2, 4, 6, 8], 1, 6),
        ([2, 4, 6, 8], 1, 2),
        ([2, 4, 6, 8], 1, 0),
        ([2, 4, 6, 8], 1, 100),
        ([1, 2, 3, 4], 1, 4),
        ([1, 3, 5], 5, 5),
        ([2, 2, 2], 0, 2),
        ([2, 2, 2], 1, 2),
        ([2, 2, 2], 2, 2),
    ]
    for _ in range(25):
        n = rng.randint(0, 5)
        a = sorted(rng.choice([1, 2, 3, 4, 6, 8]) for _ in range(n))
        budget = rng.randint(0, 3)
        threshold = rng.choice([0, 2, 4, 6, 8, 100])
        cases.append((a, budget, threshold))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        a = sorted(rng.randint(1, 10000) for _ in range(n))
        budget = rng.choice([1, 2])
        threshold = a