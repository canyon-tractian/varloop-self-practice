import random

SPEC = '''count_lattice_paths_with_xor_color_parity_budget(n, m, target_xor, budget)
Count monotone lattice paths from (0,0) to (n,m) using steps (1,0) and (0,1).
Color of a horizontal edge from (i,j) to (i+1,j) is i & 1.
Color of a vertical edge from (i,j) to (i,j+1) is j & 1.
For a path, let xor_color be the bitwise xor of all edge colors (each color is 0 or 1), and let ones be the number of edges whose color is 1.
Return the number of paths such that xor_color == target_xor and ones <= budget.
target_xor is 0 or 1; budget is an integer with 0 <= budget <= n + m.
Limits: 0 <= n,m <= 160, 0 <= target_xor <= 1, 0 <= budget <= n + m. The largest inputs must be solved in about a second.
Worked example: count_lattice_paths_with_xor_color_parity_budget(1, 1, 0, 2) returns 2.'''

ENTRY = "count_lattice_paths_with_xor_color_parity_budget"

def brute(n, m, target_xor, budget):
    count = 0

    def rec(i, j, xor_color, ones):
        nonlocal count
        if i == n and j == m:
            if xor_color == target_xor and ones <= budget:
                count += 1
            return
        if i < n:
            c = i & 1
            rec(i + 1, j, xor_color ^ c, ones + c)
        if j < m:
            c = j & 1
            rec(i, j + 1, xor_color ^ c, ones + c)

    rec(0, 0, 0, 0)
    return count

def gen_small(rng):
    return [
        (0, 0, 0, 0),
        (0, 0, 1, 0),
        (0, 1, 0, 0),
        (0, 1, 0, 1),
        (1, 0, 0, 0),
        (1, 0, 0, 1),
        (1, 1, 0, 0),
        (1, 1, 0, 1),
        (1, 1, 0, 2),
        (1, 1, 1, 2),
        (2, 0, 0, 0),
        (2, 0, 0, 1),
        (2, 0, 0, 2),
        (0, 2, 0, 0),
        (0, 2, 0, 1),
        (0, 2, 0, 2),
        (2, 1, 0, 0),
        (2, 1, 0, 1),
        (2, 1, 0, 2),
        (2, 1, 0, 3),
        (2, 1, 1, 3),
        (1, 2, 0, 0),
        (1, 2, 0, 1),
        (1, 2, 0, 2),
        (1, 2, 0, 3),
        (1, 2, 1, 3),
        (2, 2, 0, 0),
        (2, 2, 0, 1),
        (2, 2, 0, 2),
        (2, 2, 0, 3),
        (2, 2, 0, 4),
        (2, 2, 1, 4),
        (3, 1, 0, 0),
        (3, 1, 0, 2),
        (3, 1, 1, 4),
        (3, 2, 0, 3),
        (3, 2, 1, 5),
    ]

def gen_large(rng):
    return [
        (160, 160, 0, 320),
        (160, 150, 1, 300),
        (150, 160, 0, 310),
    ]
