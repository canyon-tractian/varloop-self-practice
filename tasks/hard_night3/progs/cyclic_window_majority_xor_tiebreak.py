import random

SPEC = '''
cyclic_window_majority_xor_tiebreak(s, k, target)

Given a binary circular string s of length n (each character is '0' or '1'), a window size k, and a target bit target in {0, 1}, count the starting positions i in range(n) whose cyclic window has majority XOR equal to target.

For start i, the window bits are b_j = s[(i + j) mod n] for j = 0, ..., k - 1.
Let ones = sum(b_j) and zeros = k - ones.
The majority bit m is:
  1 if ones > zeros,
  0 if zeros > ones,
  0 if ones == zeros (lexicographic tiebreak: choose the smaller bit).
Let p = ones mod 2 (the XOR of the window bits).
The majority XOR is x = p XOR m.
Return the number of i in range(n) such that x == target.

Input limits: n may be 0; otherwise 1 <= k <= n; target is 0 or 1. n is at most 200000. The solution must handle the largest sizes in about a second.

Worked example:
cyclic_window_majority_xor_tiebreak("0110", 2, 0) == 1
'''

ENTRY = "cyclic_window_majority_xor_tiebreak"


def brute(s, k, target):
    n = len(s)
    if n == 0:
        return 0
    count = 0
    for i in range(n):
        bits = [1 if s[(i + j) % n] == '1' else 0 for j in range(k)]
        ones = sum(bits)
        zeros = k - ones
        if ones > zeros:
            m = 1
        elif zeros > ones:
            m = 0
        else:
            m = 0
        p = ones % 2
        x = p ^ m
        if x == target:
            count += 1
    return count


def gen_small(rng):
    return [
        ("", 0, 0),
        ("0", 1, 0),
        ("1", 1, 1),
        ("01", 2, 0),
        ("01", 2, 1),
        ("00", 2, 0),
        ("11", 2, 1),
        ("010", 2, 0),
        ("010", 3, 0),
        ("010", 3, 1),
        ("0011", 2, 0),
        ("0011", 4, 0),
        ("0101", 2, 1),
        ("0101", 4, 0),
        ("1111", 4, 1),
        ("0000", 4, 0),
        ("1010", 3, 0),
        ("1010", 3, 1),
        ("1100", 2, 0),
        ("1100", 4, 0),
        ("1001", 4, 0),
        ("1001", 2, 0),
        ("0110", 2, 1),
        ("0110", 4, 1),
        ("0010", 3, 0),
        ("0010", 3, 1),
        ("101", 3, 0),
        ("101", 3, 1),
    ]


def gen_large(rng):
    cases = []
    for n, k in [(120000, 60000), (150000, 75000), (180000, 90000)]:
        s = ''.join('1' if rng.random() < 0.5 else '0' for _ in range(n))
        target = rng.choice([0, 1])
        cases.append((s, k, target))
    return cases
