import itertools

SPEC = '''
digit_carry_quota_counting_digits_dp(lo, hi, length, quota)

Return the number of integers that satisfy all of the following rules.

Input rules:
- lo and hi are integers with 1 <= lo <= hi <= 9.
- length is an integer with 1 <= length <= 80.
- quota is an integer with 0 <= quota <= length.
- Consider every integer having exactly length decimal digits, where every digit is between lo and hi inclusive. The leading digit is automatically nonzero.
- Let n be such an integer. Let r be the integer obtained by reversing the decimal digit string of n. Since all digits are nonzero, r has the same number of digits as n.
- Compute n + r in decimal. A carry occurs at a column when the sum of the two digits in that column plus the incoming carry is at least 10. A final carry out of the most significant column also counts as one carry.
- Count integers whose n + r produces at most quota carries. Return the count as a Python integer.

Input size limits:
- length may be as large as 80.
- lo and hi may range over 1..9.
- quota may be as large as length.
- The solution must handle the largest sizes in about a second.

Worked example:
- digit_carry_quota_counting_digits_dp(1, 9, 2, 1) == 36
'''

ENTRY = "digit_carry_quota_counting_digits_dp"


def brute(lo, hi, length, quota):
    count = 0
    for digits in itertools.product(range(lo, hi + 1), repeat=length):
        n = int("".join(str(d) for d in digits))
        r = int("".join(str(d) for d in reversed(digits)))
        a, b = n, r
        carry = 0
        carries = 0
        while a or b or carry:
            da = a % 10
            db = b % 10
            s = da + db + carry
            if s >= 10:
                carries += 1
                carry = 1
            else:
                carry = 0
            a //= 10
            b //= 10
        if carries <= quota:
            count += 1
    return count


def gen_small(rng):
    return [
        (1, 1, 1, 0),
        (1, 1, 1, 1),
        (5, 5, 1, 0),
        (9, 9, 1, 0),
        (1, 2, 1, 0),
        (1, 2, 1, 1),
        (1, 2, 2, 0),
        (1, 2, 2, 1),
        (1, 2, 2, 2),
        (2, 3, 2, 1),
        (5, 9, 2, 0),
        (5, 9, 2, 1),
        (5, 9, 2, 2),
        (1, 9, 2, 1),
        (1, 9, 2, 2),
        (1, 3, 3, 0),
        (1, 3, 3, 1),
        (1, 3, 3, 2),
        (1, 3, 3, 3),
        (2, 4, 3, 2),
        (1, 2, 3, 1),
        (1, 2, 3, 3),
        (3, 7, 2, 1),
        (6, 8, 2, 2),
        (1, 9, 1, 0),
        (1, 9, 1, 1),
        (4, 6, 3, 1),
        (2, 8, 2, 1),
        (1, 5, 2, 0),
        (7, 9, 3, 3),
    ]


def gen_large(rng):
    return [
        (1, 9, 80, 40),
        (3, 7, 80, 80),
        (5, 6, 80, 0),
    ]
