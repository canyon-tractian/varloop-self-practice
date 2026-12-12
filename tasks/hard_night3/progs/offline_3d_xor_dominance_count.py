SPEC = '''
offline_3d_xor_dominance_count(points, T)

Given a list `points` of `n` triples `(x_i, y_i, z_i)` and an integer `T`, count ordered pairs `(i, j)` of indices `0 <= i, j < n` such that:
- `x_i <= x_j`
- `y_i >= y_j`
- `(z_i XOR z_j) <= T`

Here `XOR` is bitwise xor. The pair `(i, i)` is allowed when `T >= 0`, since `z_i XOR z_i == 0`.

Return the number of ordered pairs as a Python integer.

Input limits:
- `0 <= n <= 10000`
- `0 <= x_i, y_i, z_i <= 10**9`
- `0 <= T <= 10**9`
- The solution must handle the largest sizes in about a second.

Worked example:
`offline_3d_xor_dominance_count([(1, 10, 5), (2, 8, 3), (2, 9, 6)], 2) == 3`
'''

ENTRY = "offline_3d_xor_dominance_count"

def brute(points, T):
    n = len(points)
    count = 0
    for i in range(n):
        xi, yi, zi = points[i]
        for j in range(n):
            xj, yj, zj = points[j]
            if xi <= xj and yi >= yj and ((zi ^ zj) <= T):
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 10**9),
        ((1, 5, 7), 0),
        ((1, 5, 7), 3),
        ((1, 5, 7), 10**9),
        ((0, 10**9, 10**9), 0),
        ((0, 10**9, 10**9), 10**9),
        ((5, 5, 5), 0),
        ((5, 5, 5), 1),
        ((1, 9, 1), 1),
        ((1, 9, 1), 2),
        ((2, 8, 3), 5),
        ((1, 10, 5), 2),
        ((1, 10, 5), 3),
        ((2, 8, 3), 6),
        ((2, 9, 6), 5),
        ((1, 10, 5), 6),
        ((3, 7, 4), 7),
        ((3, 7, 4), 8),
        ((4, 6, 2), 6),
        ((4, 6, 2), 7),
        ((1, 1, 1), 0),
        ((1, 1, 1), 1),
        ((2, 2, 2), 2),
        ((2, 2, 2), 3),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        pts = [(rng.randint(0, 5), rng.randint(0, 5), rng.randint(0, 5)) for _ in range(n)]
        cases.append((pts, rng.randint(0, 7)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 10000
        pts = [(rng.randint(0, 10**9), rng.randint(0, 10**9), rng.randint(0, 10**9)) for _ in range(n)]
        T = rng.randint(0, 10**9)
        cases.append((pts, T))
    return cases
