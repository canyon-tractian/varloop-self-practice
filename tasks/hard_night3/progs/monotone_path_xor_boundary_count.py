SPEC = '''
monotone_path_xor_boundary_count(n, m, forbidden, residue)

Count monotone lattice paths from cell (0, 0) to cell (n, m) using steps (1, 0) and (0, 1).

Cell (i, j) has xor label label(i, j) = i ^ j.
A cell is a boundary cell if i == 0 or i == n or j == 0 or j == m; otherwise it is internal.
The path is valid iff:
1. Every boundary cell visited has label not in forbidden.
2. The xor of the labels of all internal cells visited has low two bits equal to residue, i.e. (xor of internal labels) mod 4 == residue. The empty xor is 0.

Return the number of valid paths modulo 1000000007.

Input limits: 0 <= n, m <= 300; forbidden is a list of at most 30 integers from 0 to 511; residue is an integer from 0 to 3. The solution must handle the largest inputs in about one second.

Worked example:
monotone_path_xor_boundary_count(1, 1, [], 0) == 2
There are two monotone paths from (0, 0) to (1, 1); all cells are boundary, none is forbidden, there are no internal cells, and 0 mod 4 == 0.
'''

ENTRY = "monotone_path_xor_boundary_count"

def brute(n, m, forbidden, residue):
    MOD = 1000000007
    forb = set(forbidden)
    count = 0

    def rec(i, j, acc):
        nonlocal count
        if i == n and j == m:
            if (acc & 3) == residue:
                count = (count + 1) % MOD
            return
        for di, dj in ((1, 0), (0, 1)):
            ni, nj = i + di, j + dj
            if ni > n or nj > m:
                continue
            label = ni ^ nj
            boundary = (ni == 0 or ni == n or nj == 0 or nj == m)
            if boundary:
                if label in forb:
                    continue
                nacc = acc
            else:
                nacc = acc ^ label
            rec(ni, nj, nacc)

    rec(0, 0, 0)
    return count

def gen_small(rng):
    tuples = [
        (0, 0, [], 0),
        (0, 0, [0], 0),
        (0, 0, [], 1),
        (0, 3, [], 0),
        (3, 0, [], 0),
        (0, 2, [2], 0),
        (2, 0, [2], 0),
        (1, 1, [], 0),
        (1, 1, [1], 0),
        (1, 1, [0], 0),
        (2, 2, [], 0),
        (2, 2, [0, 1, 2, 3], 0),
        (2, 2, [], 1),
        (2, 2, [], 2),
        (2, 2, [], 3),
        (3, 3, [0, 1, 2, 3, 4, 5, 6, 7], 0),
        (3, 3, [5], 1),
        (4, 1, [], 0),
        (1, 4, [], 0),
        (4, 4, [7], 3),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        forbidden = [rng.randint(0, 7) for _ in range(rng.randint(0, 3))]
        residue = rng.randint(0, 3)
        tuples.append((n, m, forbidden, residue))
    return tuples

def gen_large(rng):
    return [
        (300, 300, [rng.randint(0, 511) for _ in range(20)], rng.randint(0, 3)),
        (280, 300, [rng.randint(0, 511) for _ in range(30)], rng.randint(0, 3)),
        (300, 250, [rng.randint(0, 511) for _ in range(10)], rng.randint(0, 3)),
    ]
