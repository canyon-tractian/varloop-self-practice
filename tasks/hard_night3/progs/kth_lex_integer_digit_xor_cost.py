import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
kth_lex_integer_digit_xor_cost(k)

Find the kth-smallest positive integer n such that its digit xor cost stays under a dynamic cap.

Definitions:
- The decimal representation of n has no leading zeros.
- digit_xor_cost(n) is the bitwise XOR of the decimal digits of n, where each digit is treated as its integer value 0-9.
- cap(n) is the number of decimal digits of n.
- n is valid iff digit_xor_cost(n) <= cap(n).
- Return the kth-smallest valid positive integer n in increasing numeric order.
- If k < 1, return None.
- k is guaranteed to be achievable.

Input size limits:
- 1 <= k <= 6,000,000,000,000.
- The answer is at most a 13-digit integer.
- A correct solution must handle the largest allowed k in about one second.

Worked example:
- k = 25 -> 98.
  The first 25 valid integers begin: 1, 10, 11, 13, 20, 22, 23, 31, 32, 33, 44, 45, 46, 54, 55, 57, 64, 66, 67, 75, 76, 77, 88, 89, 98.
'''

ENTRY = "kth_lex_integer_digit_xor_cost"

def brute(k):
    if not isinstance(k, int) or k < 1:
        return None
    n = 1
    seen = 0
    while True:
        s = str(n)
        cost = 0
        for ch in s:
            cost ^= (ord(ch) - ord('0'))
        if cost <= len(s):
            seen += 1
            if seen == k:
                return n
        n += 1

def gen_small(rng):
    ks = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14,
          15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
    return [(k,) for k in ks]

def gen_large(rng):
    return [(10**12,), (3 * 10**12,), (5 * 10**12,)]
