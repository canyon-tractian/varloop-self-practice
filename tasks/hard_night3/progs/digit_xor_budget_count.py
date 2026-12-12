SPEC = '''
digit_xor_budget_count: Given N and B, return the number of integers in [0, N] whose xor of decimal digits is at most B.

Signature:
    digit_xor_budget_count(N, B)

Definition:
    For an integer x in [0, N], let xor_digits(x) be the bitwise xor of the decimal digits of x.
    Return the count of integers x in [0, N] such that xor_digits(x) <= B.

Rules:
    - N is a nonnegative integer.
    - B is a nonnegative integer.
    - The digit xor of decimal digits is at most 15.
    - If B >= 15, the answer is N + 1.
    - Input size limits: 0 <= N <= 10^18, 0 <= B <= 255.
    - The solution must handle the largest sizes in about a second.

Worked example:
    digit_xor_budget_count(10, 1) == 3
    The qualifying integers are 0, 1, and 10.
'''

ENTRY = "digit_xor_budget_count"

def brute(N, B):
    def digit_xor(x):
        s = 0
        if x == 0:
            return 0
        while x:
            s ^= x % 10
            x //= 10
        return s
    return sum(1 for x in range(N + 1) if digit_xor(x) <= B)

def gen_small(rng):
    return [
        (0, 0),
        (0, 15),
        (1, 0),
        (1, 1),
        (2, 1),
        (9, 15),
        (10, 1),
        (10, 0),
        (11, 0),
        (12, 1),
        (15, 15),
        (19, 9),
        (20, 1),
        (25, 7),
        (31, 15),
        (99, 15),
        (100, 0),
        (100, 1),
        (101, 1),
        (123, 5),
        (199, 15),
        (255, 15),
        (256, 3),
        (999, 15),
        (1000, 7),
        (1234, 15),
        (9999, 15),
        (10000, 0),
        (12345, 15),
        (777, 6),
    ]

def gen_large(rng):
    return [
        (10 ** 18, 15),
        (10 ** 18 - 1, 7),
        (10 ** 17, 0),
    ]
