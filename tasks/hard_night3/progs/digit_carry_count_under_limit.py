import itertools

SPEC = '''
digit_carry_count_under_limit(b, n, k, y)

Count base-b digit strings of length n whose carry count in a specified addition stays within a fixed limit.

Arguments:
- b: integer base, 2 <= b <= 10.
- n: integer length, 0 <= n <= 200.
- k: integer carry limit, 0 <= k <= n.
- y: string of length n over digits 0..b-1, representing the fixed operand.

Consider every string x of length n over digits 0..b-1. Interpret x and y as base-b integers, allowing leading zeros. Add them digit by digit from least significant to most significant. A carry occurs at a position when the sum of the two digits plus the incoming carry is at least b. Count carries at all n positions, including a carry out of the most significant position. Do not count an incoming carry before position 0.

Return the number of strings x whose carry count is at most k.

Input size limits: n may be as large as 200, b may be as large as 10, and k may be as large as n. The solution must handle the largest allowed inputs in about one second.

Worked example:
digit_carry_count_under_limit(2, 2, 1, "01") == 3
'''

ENTRY = "digit_carry_count_under_limit"

def brute(b, n, k, y):
    answer = 0
    for tup in itertools.product(range(b), repeat=n):
        carry = 0
        carries = 0
        for i in range(n - 1, -1, -1):
            digit_sum = tup[i] + int(y[i]) + carry
            if digit_sum >= b:
                carries += 1
                carry = 1
            else:
                carry = 0
        if carries <= k:
            answer += 1
    return answer

def gen_small(rng):
    return [
        (2, 0, 0, ""),
        (2, 1, 0, "0"),
        (2, 1, 0, "1"),
        (2, 1, 1, "1"),
        (2, 2, 0, "00"),
        (2, 2, 0, "01"),
        (2, 2, 1, "01"),
        (2, 2, 2, "11"),
        (2, 3, 0, "000"),
        (2, 3, 1, "111"),
        (2, 3, 2, "101"),
        (2, 3, 3, "111"),
        (3, 0, 0, ""),
        (3, 1, 0, "0"),
        (3, 1, 0, "2"),
        (3, 1, 1, "2"),
        (3, 2, 0, "00"),
        (3, 2, 1, "22"),
        (3, 2, 2, "11"),
        (3, 3, 1, "222"),
        (4, 2, 1, "33"),
        (5, 2, 2, "44"),
        (6, 2, 1, "55"),
        (7, 2, 2, "66"),
        (8, 2, 2, "77"),
        (9, 2, 2, "88"),
        (10, 2, 2, "99"),
        (10, 1, 0, "9"),
    ]

def gen_large(rng):
    return [
        (10, 200, 5, "".join(rng.choice("0123456789") for _ in range(200))),
        (2, 200, 0, "".join(rng.choice("01") for _ in range(200))),
        (10, 200, 200, "".join(rng.choice("0123456789") for _ in range(200))),
    ]
