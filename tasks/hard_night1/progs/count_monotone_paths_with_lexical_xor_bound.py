SPEC = '''
count_monotone_paths_with_lexical_xor_bound(n, m, limit, tie, budget)

Count lattice paths from (0, 0) to (n, m) using only steps
R = (1, 0) and U = (0, 1).

For a step leaving cell (x, y), compute the lexicographic key
(x XOR y, x). The step is bad if
(x XOR y, x) > (limit, tie)
under lexicographic comparison of the two-component tuples.
Otherwise it is good.

A path is valid when the number of bad steps on it is at most budget.
Return the number of valid paths as a Python integer.

Rules:
- n and m are nonnegative integers.
- limit and tie are nonnegative integers.
- budget is a nonnegative integer.
- The path starts at (0, 0) and ends at (n, m).
- Only R and U steps are allowed.
- The cost of a step depends only on the cell it leaves.
- The start cell is not charged unless a step leaves it; the end cell is never charged.
- For n = 0 and m = 0, there is exactly one empty path, so return 1.

Input size limits:
- 0 <= n, m <= 90
- 0 <= limit, tie <= 1000000000
- 0 <= budget <= 4
- The solution must handle the largest sizes in about a second.

Worked example:
count_monotone_paths_with_lexical_xor_bound(2, 1, 1, 0, 1) == 2

The two valid paths are URR and RUR. The path RRU has two bad steps and is invalid.
'''

ENTRY = "count_monotone_paths_with_lexical_xor_bound"

def brute(n, m, limit, tie, budget):
    count = 0
    stack = [(0, 0, 0)]
    while stack:
        x, y, cost = stack.pop()
        if x == n and y == m:
            if cost <= budget:
                count += 1
            continue
        if cost > budget:
            continue
        c = 1 if ((x ^ y, x) > (limit, tie)) else 0
        if x < n:
            stack.append((x + 1, y, cost + c))
        if y < m:
            stack.append((x, y + 1, cost + c))
    return count

def gen_small(rng):
    return [
        (0, 0, 0, 0, 0),
        (0, 0, 5, 7, 0),
        (0, 0, 9, 9, 3),
        (0, 1, 0, 0, 0),
        (1, 0, 0, 0, 0),
        (2, 0, 0, 0, 0),
        (0, 2, 0, 0, 0),
        (1, 1, 0, 0, 0),
        (1, 1, 1, 1, 1),
        (1, 1, 1, 0, 1),
        (1, 1, 0, 1, 1),
        (1, 1, 5, 5, 0),
        (2, 1, 1, 0, 1),
        (2, 1, 1, 0, 0),
        (2, 1, 1, 0, 2),
        (2, 2, 0, 0, 1),
        (2, 2, 1, 0, 2),
        (2, 2, 2, 2, 0),
        (2, 2, 2, 2, 1),
        (2, 2, 0, 1, 1),
        (3, 1, 2, 1, 1),
        (3, 1, 2, 1, 2),
        (3, 2, 1, 0, 3),
        (3, 2, 2, 0, 2),
        (3, 3, 1, 0, 2),
        (4, 1, 0, 0, 1),
        (1, 4, 0, 0, 1),
        (2, 3, 1, 1, 2),
        (1, 3, 0, 0, 2),
        (2, 2, 3, 3, 4),
    ]

def gen_large(rng):
    return [
        (90, 90, 123456789, 987654321, 4),
        (90, 90, 0, 0, 4),
        (90, 90, 1000000000, 1000000000, 4),
    ]
