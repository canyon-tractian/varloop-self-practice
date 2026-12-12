SPEC = '''
valid_paren_path_with_xor_budget_count(n, budget)

A path is a word of length 2n over {'(', ')'} containing exactly n '(' steps and n ')' steps. Geometrically, '(' is a right step and ')' is an up step, so the path is monotone from (0, 0) to (n, n). The path is valid if every prefix has at least as many '(' as ')'.

The depth of a '(' step is the number of unmatched '(' steps before it, starting from 0. Let d_1, ..., d_n be the depths of the n '(' steps in left-to-right order. Let xor_depths be d_1 xor d_2 xor ... xor d_n. Let weight(x) be the number of 1-bits in the binary representation of x.

Return the number of valid paths for which weight(xor_depths) >= weight(budget), modulo 1000000007.

Input limits: 0 <= n <= 17 and 0 <= budget <= 2^17. The solution must handle n = 17, including budget = 31, in about one second.

Worked example: valid_paren_path_with_xor_budget_count(3, 1) returns 3.
'''

ENTRY = "valid_paren_path_with_xor_budget_count"

def brute(n, budget):
    MOD = 1_000_000_007
    target = bin(budget).count('1')
    count = 0

    def rec(open_count, close_count, depth, xor_depths):
        nonlocal count
        if open_count == n and close_count == n:
            if bin(xor_depths).count('1') >= target:
                count += 1
            return
        if open_count < n:
            rec(open_count + 1, close_count, depth + 1, xor_depths ^ depth)
        if close_count < n and depth > 0:
            rec(open_count, close_count + 1, depth - 1, xor_depths)

    rec(0, 0, 0, 0)
    return count % MOD

def gen_small(rng):
    return [
        (0, 0), (0, 1), (0, 2),
        (1, 0), (1, 1), (1, 2), (1, 3),
        (2, 0), (2, 1), (2, 2), (2, 3), (2, 4),
        (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5),
        (4, 0), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5),
        (5, 0), (5, 1), (5, 2), (5, 3), (5, 4), (5, 5),
    ]

def gen_large(rng):
    return [
        (17, 0),
        (17, 0b10101),
        (17, 0b11111),
    ]
