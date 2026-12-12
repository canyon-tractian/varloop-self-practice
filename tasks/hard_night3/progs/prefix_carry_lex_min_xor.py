import itertools

SPEC = '''
prefix_carry_lex_min_xor(n, target_xor, max_final_carry)

Given n (a nonnegative integer), target_xor (0 or 1), and max_final_carry (0 or 1), find the lexicographically smallest digit string s of length n, using digits '0' through '9', such that when s is added to its reverse digit-by-digit from the right, the XOR of the n column carry bits equals target_xor and the carry out of the most significant column is at most max_final_carry.

Return the string s, or None if no such string exists. If n is negative, or target_xor or max_final_carry is not in {0, 1}, return None. For n = 0, return '' when target_xor == 0 and max_final_carry is valid, otherwise return None.

Limits: 0 <= n <= 100000, target_xor in {0, 1}, max_final_carry in {0, 1}. A correct solution must handle n = 100000 in about a second.

Worked example: prefix_carry_lex_min_xor(3, 1, 1) == '050'.
'''

ENTRY = "prefix_carry_lex_min_xor"


def brute(n, target_xor, max_final_carry):
    def carries(s):
        m = len(s)
        carry = 0
        out = []
        for i in range(m):
            a = ord(s[m - 1 - i]) - 48
            b = ord(s[i]) - 48
            total = a + b + carry
            carry = 1 if total >= 10 else 0
            out.append(carry)
        return out

    if not isinstance(n, int) or isinstance(n, bool):
        return None
    if n < 0 or target_xor not in (0, 1) or max_final_carry not in (0, 1):
        return None
    if n == 0:
        return '' if target_xor == 0 else None

    for digits in itertools.product('0123456789', repeat=n):
        s = ''.join(digits)
        cs = carries(s)
        xor = 0
        for c in cs:
            xor ^= c
        final_carry = cs[-1] if cs else 0
        if xor == target_xor and final_carry <= max_final_carry:
            return s
    return None


def gen_small(rng):
    return [
        (0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1),
        (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1),
        (2, 0, 0), (2, 0, 1), (2, 1, 0), (2, 1, 1),
        (3, 0, 0), (3, 0, 1), (3, 1, 0), (3, 1, 1),
        (4, 0, 0), (4, 0, 1), (4, 1, 0), (4, 1, 1),
        (5, 0, 0), (5, 0, 1), (5, 1, 0), (5, 1, 1),
        (2, 2, 0), (3, 0, 2), (1, -1, 0), (4, 1, 2),
        (5, 1, 0), (2, 1, 1),
    ]


def gen_large(rng):
    return [
        (100000, 0, 0),
        (100000, 0, 1),
        (99999, 0, 1),
    ]
