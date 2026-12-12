SPEC = '''
lex_minimize_kth_integer_under_digit_weight_budget(B, k, parity)

Return the lexicographically smallest positive integer n such that:
- B is a nonnegative integer digit-weight budget, 0 <= B <= 80.
- k is an integer, 1 <= k <= 9.
- parity is 0 or 1.
- The decimal digits of n, written d_1 d_2 ... d_m without leading zeros, have digit weight sum(d_i) <= B.
- Positions are 1-based from the left. Consider digits at positions i where i % k == 0. Let X be their XOR, with empty XOR equal to 0. The kth digit rank condition is (X & 1) == parity.
- Lexicographic order compares decimal strings; if one string is a prefix of another, the shorter string is smaller.

Return the integer value of the lexicographically smallest valid n. Return None if no positive integer satisfies the conditions.

Input limits: 0 <= B <= 80, 1 <= k <= 9, parity in {0, 1}. The solution must handle the largest sizes in about one second.

Worked example:
lex_minimize_kth_integer_under_digit_weight_budget(2, 2, 1) == 11
'''

ENTRY = "lex_minimize_kth_integer_under_digit_weight_budget"

def brute(B, k, parity):
    if not (0 <= B <= 80) or not (1 <= k <= 9) or parity not in (0, 1):
        raise ValueError("argument out of range")

    def solve(prefix):
        if prefix:
            weight = 0
            x = 0
            for idx, ch in enumerate(prefix, start=1):
                d = ord(ch) - 48
                weight += d
                if idx % k == 0:
                    x ^= d
            if weight <= B and (x & 1) == parity:
                return int(prefix)
        if len(prefix) >= k:
            return None
        start = 1 if not prefix else 0
        for d in range(start, 10):
            result = solve(prefix + str(d))
            if result is not None:
                return result
        return None

    return solve("")

def gen_small(rng):
    return [
        (0, 1, 0), (0, 1, 1), (0, 2, 0), (0, 2, 1), (0, 3, 0), (0, 3, 1),
        (1, 1, 0), (1, 1, 1), (1, 2, 0), (1, 2, 1), (1, 3, 0), (1, 3, 1),
        (2, 1, 0), (2, 1, 1), (2, 2, 0), (2, 2, 1), (2, 3, 0), (2, 3, 1),
        (3, 1, 0), (3, 1, 1), (3, 2, 0), (3, 2, 1), (3, 3, 0), (3, 3, 1),
        (4, 2, 1), (5, 3, 1), (4, 1, 1), (5, 2, 0), (6, 3, 1), (7, 1, 0), (8, 2, 1)
    ]

def gen_large(rng):
    return [
        (80, 9, 0),
        (80, 9, 1),
        (79, 9, 1)
    ]
