SPEC = '''
modular_count_for_nearest_below_search(S, M, r, q, L) -> int

Let N be the integer represented by the decimal string S. S has no leading zeros, except that S == "0" represents N == 0.

Count the integers x with 0 <= x <= N such that:
1. The decimal representation of x, without leading zeros, has length at least 1.
2. The sum of the decimal digits of x is congruent to r modulo M.
3. The number of occurrences of the digit q in the decimal representation of x is at most L.

Return that count as a Python integer.

Input limits:
- S: a decimal string of length 1 through 18.
- M: an integer with 1 <= M <= 1000.
- r: an integer with 0 <= r < M.
- q: an integer digit with 0 <= q <= 9.
- L: an integer with 0 <= L <= 5.

The solution must handle the largest allowed inputs in about a second.

Worked example:
modular_count_for_nearest_below_search("10", 2, 0, 9, 0) == 5
The qualifying integers are 0, 2, 4, 6, and 8.
'''

ENTRY = "modular_count_for_nearest_below_search"

def brute(S, M, r, q, L):
    N = int(S)
    count = 0
    for x in range(N + 1):
        s = str(x)
        if sum(int(ch) for ch in s) % M != r:
            continue
        if s.count(str(q)) > L:
            continue
        count += 1
    return count

def gen_small(rng):
    return [
        ("0", 1, 0, 0, 0),
        ("0", 2, 1, 9, 5),
        ("1", 2, 0, 1, 0),
        ("2", 3, 2, 2, 1),
        ("5", 5, 4, 5, 2),
        ("9", 2, 1, 9, 0),
        ("10", 2, 0, 9, 0),
        ("10", 3, 1, 1, 1),
        ("11", 4, 2, 1, 1),
        ("12", 5, 3, 2, 0),
        ("19", 7, 6, 9, 3),
        ("20", 2, 0, 0, 0),
        ("21", 3, 0, 2, 1),
        ("99", 10, 9, 9, 5),
        ("100", 2, 0, 1, 0),
        ("101", 3, 2, 0, 2),
        ("123", 4, 3, 3, 1),
        ("127", 5, 4, 7, 0),
        ("150", 6, 5, 5, 2),
        ("200", 8, 7, 2, 1),
        ("255", 9, 8, 5, 4),
        ("300", 10, 0, 3, 0),
        ("500", 7, 6, 0, 5),
        ("777", 11, 10, 7, 5),
        ("888", 12, 11, 8, 2),
        ("999", 13, 12, 9, 5),
        ("1234", 17, 16, 4, 3),
        ("9999", 19, 18, 9, 5),
        ("10000", 20, 19, 0, 4),
    ]

def gen_large(rng):
    return [
        ("999999999999999999", 1000, 999, 7, 5),
        ("123456789012345678", 1000, 123, 3, 2),
        ("100000000000000000", 1000, 0, 0, 5),
    ]
