SPEC = '''
lattice_carry_count_under_budget(n, m, budget) -> int

Count monotone lattice paths from (0, 0) to (n, m) using only right steps (1, 0) and up steps (0, 1).

For two nonnegative integers a and b, define carry_count(a, b) as the number of carries produced when adding a and b in base 10, including a final carry out of the most significant column. For example, carry_count(9, 1) == 1 and carry_count(5, 5) == 1.

For a path, consider every lattice point (i, j) visited, including (0, 0) and (n, m). The path's carry count is the maximum carry_count(i, j) over those visited points. Return the number of paths whose carry count is at most budget.

Input limits: 0 <= n, m <= 1000, 0 <= budget <= 5. The solution must handle the largest sizes in about one second.

Worked example: lattice_carry_count_under_budget(9, 1, 1) == 10, because every path from (0, 0) to (9, 1) has end carry_count(9, 1) == 1 and no visited point has carry count greater than 1. lattice_carry_count_under_budget(9, 1, 0) == 0.
'''

ENTRY = "lattice_carry_count_under_budget"

def brute(n, m, budget):
    def carry_count(a, b):
        total = 0
        carry = 0
        while a or b or carry:
            da = a % 10
            db = b % 10
            s = da + db + carry
            if s >= 10:
                total += 1
                carry = 1
            else:
                carry = 0
            a //= 10
            b //= 10
        return total

    count = 0

    def rec(i, j, max_carry):
        nonlocal count
        mc = max(max_carry, carry_count(i, j))
        if mc > budget:
            return
        if i == n and j == m:
            count += 1
            return
        if i < n:
            rec(i + 1, j, mc)
        if j < m:
            rec(i, j + 1, mc)

    rec(0, 0, 0)
    return count

def gen_small(rng):
    return [
        (0, 0, 0),
        (0, 0, 3),
        (0, 1, 0),
        (1, 0, 0),
        (0, 2, 0),
        (2, 0, 0),
        (0, 3, 1),
        (3, 0, 1),
        (1, 1, 0),
        (1, 1, 1),
        (2, 1, 0),
        (1, 2, 0),
        (2, 2, 0),
        (2, 2, 1),
        (3, 1, 0),
        (1, 3, 0),
        (3, 2, 1),
        (2, 3, 1),
        (4, 1, 0),
        (1, 4, 0),
        (4, 2, 1),
        (2, 4, 1),
        (4, 4, 2),
        (3, 3, 1),
        (5, 5, 2),
        (5, 5, 3),
        (4, 4, 0),
        (3, 3, 0),
        (2, 2, 2),
        (1, 1, 2),
    ]

def gen_large(rng):
    return [
        (1000, 1000, 2),
        (1000, 999, 3),
        (999, 1000, 4),
    ]
