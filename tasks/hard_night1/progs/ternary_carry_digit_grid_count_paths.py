SPEC = '''
ternary_carry_digit_grid_count_paths(n, m)

Count lattice paths from cell (0, 0) to cell (n, m) on a grid of cells indexed by (i, j), where 0 <= i <= n and 0 <= j <= m.

A path is a finite sequence of moves, each labeled by a ternary digit:
- digit 0: (i, j) -> (i + 1, j)
- digit 1: (i, j) -> (i, j + 1)
- digit 2: (i, j) -> (i + 1, j + 1)

For each column index i in 0..n, let d_i be the number of digit-1 moves whose starting cell lies in column i, and let c_i be the number of digit-2 moves whose starting cell lies in column i. Digit-0 moves do not contribute to d_i or c_i. Column i overflows when d_i + c_i >= 3. A path is valid only if no column overflows.

Return the number of valid paths from (0, 0) to (n, m) as a nonnegative integer.

Input limits: n and m are integers with 0 <= n <= 120 and 0 <= m <= 120. The solution must handle the largest sizes in about one second.

Worked example: ternary_carry_digit_grid_count_paths(1, 1) == 3. The three valid paths are digit 0 then digit 1, digit 1 then digit 0, and digit 2.
'''

ENTRY = "ternary_carry_digit_grid_count_paths"


def brute(n, m):
    count = 0

    def rec(i, j, d, c):
        nonlocal count
        if i == n and j == m:
            for col in range(n + 1):
                if d[col] + c[col] >= 3:
                    return
            count += 1
            return
        if i < n:
            rec(i + 1, j, d, c)
        if j < m:
            d2 = d.copy()
            d2[i] += 1
            rec(i, j + 1, d2, c)
        if i < n and j < m:
            c2 = c.copy()
            c2[i] += 1
            rec(i + 1, j + 1, d, c2)

    rec(0, 0, [0] * (n + 1), [0] * (n + 1))
    return count


def gen_small(rng):
    fixed = [
        (0, 0), (1, 0), (0, 1), (1, 1), (2, 0), (0, 2),
        (2, 1), (1, 2), (2, 2), (3, 3), (3, 0), (0, 3),
        (3, 1), (1, 3), (2, 3), (3, 2),
    ]
    random_tuples = [(rng.randint(0, 3), rng.randint(0, 3)) for _ in range(12)]
    return fixed + random_tuples


def gen_large(rng):
    return [(120, 120), (120, 119), (119, 120)]
