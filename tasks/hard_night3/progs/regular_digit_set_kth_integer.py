import random

SPEC = '''
regular_digit_set_kth_integer(allowed_digits, forbidden_pairs, k)

Return the kth positive integer in increasing numeric order whose decimal representation satisfies all of the following:
- every decimal digit of the integer is in allowed_digits;
- no ordered adjacent pair of consecutive decimal digits is in forbidden_pairs.

Decimal representations have no leading zeros. allowed_digits is a list of integers from 0 to 9 and may be empty. forbidden_pairs is a list of two-element lists [a, b], where a and b are integers from 0 to 9; a pair [a, b] forbids consecutive digits a followed by b. k is a positive integer. If there are fewer than k such integers, return -1.

Input size limits: |allowed_digits| <= 10, |forbidden_pairs| <= 20, and 1 <= k <= 10^18. The kth integer, when it exists, has at most 18 digits.

Worked example:
regular_digit_set_kth_integer([1, 2], [[1, 2]], 4) == 21
because the qualifying integers begin 1, 2, 11, 21, 22, ...
'''

ENTRY = "regular_digit_set_kth_integer"

def brute(allowed_digits, forbidden_pairs, k):
    allowed = {str(d) for d in allowed_digits}
    if not allowed:
        return -1
    forbidden = {tuple(str(x) for x in pair) for pair in forbidden_pairs}
    count = 0
    n = 1
    while True:
        s = str(n)
        if all(ch in allowed for ch in s):
            ok = True
            for i in range(len(s) - 1):
                if (s[i], s[i + 1]) in forbidden:
                    ok = False
                    break
            if ok:
                count += 1
                if count == k:
                    return n
        n += 1

def gen_small(rng):
    return [
        ([1, 2], [[1, 2]], 1),
        ([1, 2], [[1, 2]], 2),
        ([1, 2], [[1, 2]], 3),
        ([1, 2], [[1, 2]], 4),
        ([1, 2], [[1, 2]], 5),
        ([1, 2], [[1, 2]], 6),
        ([5], [], 1),
        ([5], [], 2),
        ([5], [], 3),
        ([0, 1], [], 1),
        ([0, 1], [], 2),
        ([0, 1], [], 3),
        ([0, 1], [], 4),
        ([1, 2, 3], [], 5),
        ([1, 2, 3], [], 6),
        ([1, 2, 3], [], 7),
        ([1, 2, 3], [[1, 2]], 1),
        ([1, 2, 3], [[1, 2]], 2),
        ([1, 2, 3], [[1, 2]], 3),
        ([1, 2, 3], [[1, 2]], 4),
        ([1, 2, 3], [[1, 2]], 5),
        ([1, 2, 3], [[1, 2]], 6),
        ([1, 2, 3], [[1, 2]], 7),
        ([1, 2, 3], [[1, 2]], 8),
        ([1, 2, 3], [[1, 2]], 9),
        ([1, 2, 3], [[1, 2]], 10),
        ([1, 2, 3], [[1, 2]], 11),
        ([1, 2], [[1, 2], [2, 1]], 1),
        ([1, 2], [[1, 2], [2, 1]], 2),
        ([], [], 1),
        ([1], [[2, 3]], 1),
    ]

def gen_large(rng):
    return [
        ([1, 2, 3], [[1, 2]], 10 ** 18),
        ([0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
         [[0, 1], [1, 0], [2, 3], [3, 2], [4, 5], [5, 4], [6, 7], [7, 6], [8, 9], [9, 8]],
         10 ** 18),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], [], 10 ** 18),
    ]
