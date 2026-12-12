SPEC = '''
lexicographically_smallest_grid_derangement(n, fixed)

You are given an n by n grid with 0-based row and column indices 0 through n-1.
Place exactly one 1 in every row and exactly one 1 in every column.
No cell (i, i) may contain a 1.
Some cells are prefilled: `fixed` is a list of `(r, c, v)` tuples, where `r` and `c` are valid cell indices and `v` is either 0 or 1.
A fixed cell with v == 1 must contain a 1. A fixed cell with v == 0 must contain a 0.
Each cell appears at most once in `fixed`, with one value.

Return the list of `(r, c)` tuples for all cells containing a 1, sorted by increasing row.
Compare two returned lists lexicographically, comparing tuples element by element: a tuple with a smaller row is smaller, and tuples with the same row are compared by column.
Return the lexicographically smallest valid list. If no valid placement exists, return `[]`.

Input size limits: 1 <= n <= 12; `fixed` has length at most 8; all indices are valid; all v values are 0 or 1; at most one fixed value is given per cell. The solution must handle the largest cases, n = 12 with up to 8 fixed cells, in about one second.

Worked example:
lexicographically_smallest_grid_derangement(3, [])
returns [(0, 1), (1, 2), (2, 0)]
'''

ENTRY = "lexicographically_smallest_grid_derangement"

def brute(n, fixed):
    import itertools
    best = None
    for p in itertools.permutations(range(n)):
        ok = True
        for i in range(n):
            if p[i] == i:
                ok = False
                break
        if not ok:
            continue
        for r, c, v in fixed:
            if v == 1:
                if p[r] != c:
                    ok = False
                    break
            elif v == 0:
                if p[r] == c:
                    ok = False
                    break
            else:
                ok = False
                break
        if not ok:
            continue
        placement = [(i, p[i]) for i in range(n)]
        if best is None or placement < best:
            best = placement
    return best if best is not None else []

def gen_small(rng):
    cases = [
        (1, []),
        (1, [(0, 0, 1)]),
        (1, [(0, 0, 0)]),
        (2, []),
        (2, [(0, 0, 1)]),
        (2, [(0, 1, 1)]),
        (2, [(1, 0, 1)]),
        (2, [(0, 0, 0)]),
        (2, [(0, 1, 0)]),
        (3, []),
        (3, [(0, 1, 1)]),
        (3, [(0, 1, 1), (1, 2, 1)]),
        (3, [(0, 1, 1), (1, 0, 1)]),
        (3, [(0, 0, 0), (1, 1, 0), (2, 2, 0)]),
        (3, [(0, 2, 1), (1, 0, 1)]),
        (4, []),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)]),
        (4, [(0, 1, 1), (1, 0, 1)]),
        (4, [(0, 0, 0), (1, 1, 0), (2, 2, 0), (3, 3, 0)]),
        (4, [(0, 3, 1), (1, 2, 1), (2, 1, 1), (3, 0, 1)]),
        (5, []),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)]),
        (5, [(0, 2, 1), (1, 3, 1), (2, 4, 1), (3, 0, 1), (4, 1, 1)]),
        (5, [(0, 0, 0), (1, 1, 0), (2, 2, 0), (3, 3, 0), (4, 4, 0)]),
        (5, [(0, 1, 1), (0, 2, 1)]),
    ]
    for _ in range(15):
        n = rng.randint(1, 5)
        fixed = []
        used = set()
        for _ in range(rng.randint(0, 4)):
            r = rng.randrange(n)
            c = rng.randrange(n)
            if (r, c) in used:
                continue
            v = rng.randint(0, 1)
            fixed.append((r, c, v))
            used.add((r, c))
        cases.append((n, fixed))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 12
        while True:
            p = list(range(n))
            rng.shuffle(p)
            if all(p[i] != i for i in range(n)):
                break
        fixed = []
        used = set()
        rows = list(range(n))
        rng.shuffle(rows)
        for r in rows[:3]:
            fixed.append((r, p[r], 1))
            used.add((r, p[r]))
        zeros = 0
        attempts = 0
        while zeros < 3 and attempts < 1000:
            attempts += 1
            r = rng.randrange(n)
            c = rng.randrange(n)
            if c == p[r]:
                continue
            if (r, c) in used:
                continue
            fixed.append((r, c, 0))
            used.add((r, c))
            zeros += 1
        cases.append((n, fixed))
    return cases
