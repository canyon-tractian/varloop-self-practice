import random
from itertools import permutations

SPEC = '''
digit_dp_carry_bounded_permutation_count(n, k, max_carry, forbidden_prefix)

Count permutations p of the digits 0, 1, ..., n-1 (n between 1 and 10) such that:
1. Exactly k digits of p are odd.
2. When p is added to its reverse q = p[::-1] as n-digit strings with leading zeros allowed, every carry out of a decimal position is at most max_carry. Since digits are 0-9, max_carry is 0 or 1. The final carry beyond the most significant digit is also checked.
3. p does not start with forbidden_prefix. forbidden_prefix is a string of digits of length at most n; the empty string imposes no prefix constraint.

Return the integer count.

Input limits: 1 <= n <= 10, 0 <= k <= number of odd digits among 0..n-1, max_carry in {0, 1}, and forbidden_prefix is a digit string of length at most n. The largest inputs have n = 10 and must be handled in about one second.

Worked example:
digit_dp_carry_bounded_permutation_count(2, 1, 1, "") == 2
'''

ENTRY = "digit_dp_carry_bounded_permutation_count"


def brute(n, k, max_carry, forbidden_prefix):
    digits = list(range(n))
    count = 0
    for perm in permutations(digits):
        p = ''.join(str(d) for d in perm)
        if forbidden_prefix and not p.startswith(forbidden_prefix):
            continue
        if sum(1 for d in perm if d % 2 == 1) != k:
            continue
        q = p[::-1]
        carry = 0
        ok = True
        for i in range(n):
            s = int(p[n - 1 - i]) + int(q[n - 1 - i]) + carry
            c = s // 10
            if c > max_carry:
                ok = False
                break
            carry = c
        if ok:
            count += 1
    return count


def gen_small(rng):
    return [
        (1, 0, 0, ""),
        (1, 0, 1, ""),
        (1, 0, 0, "0"),
        (1, 0, 1, "0"),
        (1, 0, 0, "1"),
        (1, 0, 1, "1"),
        (2, 0, 0, ""),
        (2, 1, 0, ""),
        (2, 1, 1, ""),
        (2, 0, 1, ""),
        (2, 1, 0, "0"),
        (2, 1, 1, "0"),
        (2, 1, 0, "1"),
        (2, 1, 1, "1"),
        (2, 1, 0, "01"),
        (2, 1, 1, "01"),
        (2, 1, 0, "10"),
        (2, 1, 1, "10"),
        (2, 1, 0, "11"),
        (2, 1, 1, "11"),
        (2, 0, 0, "01"),
        (2, 0, 1, "10"),
        (3, 0, 0, ""),
        (3, 1, 0, ""),
        (3, 1, 1, ""),
        (3, 0, 1, ""),
        (3, 1, 0, "0"),
        (3, 1, 1, "0"),
        (3, 1, 0, "1"),
        (3, 1, 1, "1"),
        (3, 1, 0, "01"),
        (3, 1, 1, "01"),
        (3, 1, 0, "12"),
        (3, 1, 1, "12"),
        (3, 1, 0, "11"),
        (3, 1, 1, "11"),
        (3, 0, 0, "012"),
        (3, 1, 1, "210"),
    ]


def gen_large(rng):
    return [
        (10, 5, 1, ""),
        (10, 5, 0, ""),
        (10, 4, 1, "0"),
    ]
