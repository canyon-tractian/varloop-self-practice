import random

SPEC = '''
digit_carry_window_count_digits(n, window_sizes)

n is a nonnegative integer given as a Python int. window_sizes is a list of positive integers.
Write the decimal digits of n from least significant to most significant as d_0, d_1, ..., d_{L-1}.
For a digit position i, define run(i) as the length of the consecutive run of 9s starting at i and moving toward more significant positions; run(i) = 0 if d_i != 9.
For a window size w, a window is a block of w consecutive digit positions starting at a multiple of w. A carry starting at position i crosses the boundary after position p-1, where p is a positive multiple of w, iff i < p <= i + run(i). Let cross(i, w) be the number of such crossed boundaries. Position i qualifies for w iff cross(i, w) >= w.
Return a list of integers, one for each w in window_sizes, in the same order: the number of digit positions i in [0, L) that qualify for w.

Limits: 0 <= n < 10^60000, len(window_sizes) <= 20, and every window size is between 1 and 10000. A good solution must handle the largest inputs in about one second.

Worked example:
digit_carry_window_count_digits(999999999, [2, 3]) == [6, 3]
'''

ENTRY = "digit_carry_window_count_digits"


def brute(n, window_sizes):
    s = str(n)
    d = [int(ch) for ch in reversed(s)]
    L = len(d)

    def run(i):
        r = 0
        j = i
        while j < L and d[j] == 9:
            r += 1
            j += 1
        return r

    def cross(i, w):
        r = run(i)
        if r == 0:
            return 0
        p = ((i // w) + 1) * w
        cnt = 0
        while p <= i + r:
            cnt += 1
            p += w
        return cnt

    out = []
    for w in window_sizes:
        cnt = 0
        for i in range(L):
            if cross(i, w) >= w:
                cnt += 1
        out.append(cnt)
    return out


def gen_small(rng):
    return [
        (0, []),
        (0, [1]),
        (9, [1]),
        (9, [2]),
        (99, [1]),
        (99, [2]),
        (99, [3]),
        (100, [1]),
        (100, [2]),
        (999, [2]),
        (999, [3]),
        (999, [4]),
        (1000, [1, 2, 3]),
        (123, [1, 2]),
        (111, [1, 2, 3]),
        (9999, [2, 3, 4]),
        (1234, [1, 2, 3, 4]),
        (999999, [2, 3, 6]),
        (999999, [1, 2, 3, 4, 5, 6]),
        (5, [1, 2, 3]),
        (10, [1, 2]),
        (20, [1, 2]),
        (90, [1, 2]),
        (909, [1, 2, 3]),
        (9990, [1, 2, 3]),
        (123456789, [1, 2, 3, 4, 5]),
        (999999999, [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        (1234567890123456789, [1, 2, 3]),
    ]


def gen_large(rng):
    n1 = int("9" * 59999 + "1")
    n2 = int("9" * 60000)
    n3 = int("8" * 29999 + "9" * 30000 + "1")
    return [
        (n1, [1, 2, 100]),
        (n2, [1, 2, 100]),
        (n3, [1, 2, 100]),
    ]
