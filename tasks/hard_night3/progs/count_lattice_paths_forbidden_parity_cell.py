import random

SPEC = '''
count_lattice_paths_forbidden_parity_cell(n, m, p, forbidden)

Count monotone lattice paths from (0, 0) to (n, m) using steps (1, 0) and (0, 1).

For a cell (i, j), define its parity-pair index as
    s = 2 * (i % 2) + (j % 2)
which is one of {0, 1, 2, 3}. The cell is forbidden iff
    (s % p) is in the set(forbidden).
The start cell and the target cell are also cells and may be forbidden.

Return the number of paths whose every visited cell is allowed, modulo 10**9 + 7.

Input limits:
- n and m are nonnegative integers, each at most 10**9.
- p is a prime between 2 and 97 inclusive.
- forbidden is a list of integers in [0, p); duplicates are ignored.
- The solution must handle the largest sizes in about a second.

Worked example:
    count_lattice_paths_forbidden_parity_cell(2, 2, 5, [1])
returns 1.

Do not return the unreduced count; return it modulo 10**9 + 7.
'''

ENTRY = "count_lattice_paths_forbidden_parity_cell"

def brute(n, m, p, forbidden):
    MOD = 10**9 + 7
    forb = set(int(x) % p for x in forbidden)

    def forbidden_cell(i, j):
        s = 2 * (i % 2) + (j % 2)
        return (s % p) in forb

    if forbidden_cell(0, 0):
        return 0

    dp = [[0] * (m + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i in range(n + 1):
        for j in range(m + 1):
            if i == 0 and j == 0:
                continue
            if forbidden_cell(i, j):
                continue
            total = 0
            if i > 0:
                total += dp[i - 1][j]
            if j > 0:
                total += dp[i][j - 1]
            dp[i][j] = total % MOD
    return dp[n][m]

def gen_small(rng):
    tuples = [
        (0, 0, 2, []),
        (0, 0, 2, [0]),
        (0, 0, 3, [0]),
        (0, 0, 5, [0, 1, 2, 3]),
        (0, 0, 7, [4]),
        (0, 4, 2, [1]),
        (4, 0, 2, [0]),
        (0, 3, 3, [0]),
        (3, 0, 3, [0]),
        (1, 1, 2, []),
        (1, 1, 2, [1]),
        (1, 1, 3, [0]),
        (1, 1, 5, [3]),
        (1, 1, 5, [4]),
        (2, 2, 2, []),
        (2, 2, 2, [0]),
        (2, 2, 3, [0]),
        (2, 2, 3, [1]),
        (2, 2, 5, [1, 3]),
        (3, 3, 2, [0, 1]),
        (3, 3, 3, [0, 1, 2]),
        (4, 2, 5, [2]),
        (2, 4, 7, [5]),
        (4, 4, 2, [0, 1]),
        (5, 1, 3, [0, 1]),
        (1, 5, 5, [0, 1, 2, 3]),
        (3, 1, 5, [0, 2]),
        (1, 3, 5, [1, 3]),
        (2, 3, 3, [0, 2]),
        (3, 2, 2, [1]),
    ]
    for _ in range(12):
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        p = rng.choice([2, 3, 5, 7])
        k = rng.randint(0, p)
        forb = list(rng.sample(range(p), k))
        tuples.append((n, m, p, forb))
    return tuples

def gen_large(rng):
    return [
        (10**9, 999999999, 2, [0]),
        (10**9, 10**9, 3, [0, 1]),
        (999999999, 10**9, 97, [0, 1, 2, 3]),
    ]
