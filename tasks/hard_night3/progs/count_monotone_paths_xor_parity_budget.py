import random

SPEC = '''
count_monotone_paths_xor_parity_budget(n, m, B, forbidden)

Count monotone paths from cell (0, 0) to cell (n, m) on a grid of cells (i, j),
where 0 <= i <= n and 0 <= j <= m. A path moves only one step down (i, j) -> (i + 1, j)
or one step right (i, j) -> (i, j + 1). Cells listed in `forbidden` are blocked and may not be visited.
If (0, 0) or (n, m) is forbidden, return 0.

Each cell (i, j) has parity bit p(i, j) = (i + j) % 2. For a path, let odd_count be the number of
visited cells whose parity bit is 1. The path is valid when odd_count <= B. Return the number of valid
paths as an integer.

Input limits: n and m are integers with 0 <= n, m <= 450. B is an integer with 0 <= B <= 2.
`forbidden` is a list of [i, j] cell pairs, length at most 200, with valid coordinates.
The solution must handle the largest allowed inputs in about one second.

Worked example:
count_monotone_paths_xor_parity_budget(1, 1, 1, []) == 2
The two paths are (0,0)->(1,0)->(1,1) and (0,0)->(0,1)->(1,1); each visits exactly one odd cell.
'''

ENTRY = "count_monotone_paths_xor_parity_budget"


def brute(n, m, B, forbidden):
    forb = set((int(i), int(j)) for i, j in forbidden)
    if (0, 0) in forb or (n, m) in forb:
        return 0

    count = 0

    def rec(i, j, odd):
        nonlocal count
        if odd > B:
            return
        if i == n and j == m:
            count += 1
            return
        for di, dj in ((1, 0), (0, 1)):
            ni, nj = i + di, j + dj
            if 0 <= ni <= n and 0 <= nj <= m and (ni, nj) not in forb:
                rec(ni, nj, odd + ((ni + nj) & 1))

    rec(0, 0, 0)
    return count


def gen_small(rng):
    edge = [
        (0, 0, 0, []),
        (0, 0, 10, []),
        (0, 1, 0, []),
        (1, 0, 0, []),
        (0, 2, 1, []),
        (2, 0, 1, []),
        (1, 1, 0, []),
        (1, 1, 1, []),
        (1, 1, 5, []),
        (2, 2, 0, []),
        (2, 2, 1, []),
        (2, 2, 4, []),
        (2, 2, 2, [[1, 1]]),
        (2, 2, 2, [[0, 0]]),
        (2, 2, 2, [[2, 2]]),
        (3, 3, 3, [[1, 1], [2, 2]]),
        (3, 3, 0, []),
        (3, 3, 7, []),
        (1, 2, 1, [[1, 1]]),
        (2, 1, 1, [[1, 1]]),
        (0, 3, 3, []),
        (3, 0, 3, []),
        (2, 2, 1, [[0, 1], [1, 0]]),
        (1, 1, 1, [[0, 1]]),
        (2, 2, 2, [[1, 0], [0, 1]]),
    ]
    tuples = list(edge)
    while len(tuples) < 25:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        B = rng.randint(0, 4)
        cells = [(i, j) for i in range(n + 1) for j in range(m + 1)]
        k = rng.randint(0, min(3, len(cells)))
        forb = [list(c) for c in rng.sample(cells, k)]
        tuples.append((n, m, B, forb))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = rng.randint(380, 450)
        m = rng.randint(380, 450)
        B = 2
        k = rng.randint(80, 160)
        forb = []
        seen = set()
        while len(forb) < k:
            c = (rng.randint(0, n), rng.randint(0, m))
            if c == (0, 0) or c == (n, m) or c in seen:
                continue
            seen.add(c)
            forb.append([c[0], c[1]])
        tuples.append((n, m, B, forb))
    return tuples
