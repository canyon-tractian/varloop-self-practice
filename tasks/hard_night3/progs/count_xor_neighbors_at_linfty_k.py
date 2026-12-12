SPEC = '''
count_xor_neighbors_at_linfty_k(points, k, forbidden)

Count unordered pairs of points in a 2D grid whose infinity distance is exactly k and whose coordinate XOR is in forbidden.

Signature:
    count_xor_neighbors_at_linfty_k(points, k, forbidden)

Arguments:
    points: list of points, each point is a tuple (x, y) of nonnegative integers.
    k: nonnegative integer.
    forbidden: list of nonnegative integers.

Definitions:
    For points p = (x1, y1) and q = (x2, y2), the infinity distance is
        max(abs(x1 - x2), abs(y1 - y2)).
    The coordinate XOR of the pair is
        x1 ^ x2 ^ y1 ^ y2.
    Pairs are unordered and are counted by distinct point indices, so duplicate coordinates still form pairs.

Return value:
    An integer: the number of unordered pairs i < j such that
        max(abs(points[i][0] - points[j][0]), abs(points[i][1] - points[j][1])) == k
    and
        points[i][0] ^ points[j][0] ^ points[i][1] ^ points[j][1] is in set(forbidden).

Input size limits:
    len(points) is at most 60000.
    Coordinates are nonnegative integers up to 10^9.
    k is a nonnegative integer up to 30.
    len(forbidden) is at most 100.
    A correct solution must handle the largest inputs in about one second.

Worked example:
    points = [(0, 0), (2, 0), (0, 2), (2, 2), (5, 5)]
    k = 2
    forbidden = [0]
    returns 2
    The qualifying pairs are (0, 0)-(2, 2) and (2, 0)-(0, 2).
'''

ENTRY = "count_xor_neighbors_at_linfty_k"

def brute(points, k, forbidden):
    forb = set(forbidden)
    count = 0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        for j in range(i + 1, n):
            x2, y2 = points[j]
            if max(abs(x1 - x2), abs(y1 - y2)) != k:
                continue
            if (x1 ^ x2 ^ y1 ^ y2) in forb:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0, []),
        ([(3, 4)], 1, [0]),
        ([(5, 5), (5, 5)], 0, [0]),
        ([(5, 5), (5, 5)], 1, [0]),
        ([(0, 0), (1, 1)], 1, [0]),
        ([(0, 0), (2, 0), (0, 2), (2, 2)], 2, [0, 2]),
        ([(1, 2), (3, 4), (5, 6)], 2, [7]),
        ([(0, 0), (4, 4)], 4, [0]),
        ([(0, 0), (2, 2), (4, 4)], 2, [0, 4]),
        ([(1, 1), (1, 3), (3, 1), (3, 3)], 2, [0]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        pts = [(rng.randint(0, 4), rng.randint(0, 4)) for _ in range(n)]
        k = rng.randint(0, 2)
        forb = [rng.randint(0, 7) for _ in range(rng.randint(0, 3))]
        cases.append((pts, k, forb))
    return cases

def gen_large(rng):
    cases = []
    for k in (10, 20, 30):
        n = 60000
        pts = [(rng.randint(0, 10000), rng.randint(0, 10000)) for _ in range(n)]
        forb = [rng.randint(0, 2 ** 20) for _ in range(100)]
        cases.append((pts, k, forb))
    return cases
