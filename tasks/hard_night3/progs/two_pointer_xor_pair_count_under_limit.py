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
two_pointer_xor_pair_count_under_limit(a, b, limit) -> int

Given two nondecreasing sorted integer arrays a and b, count ordered pairs (i, j) such that (a[i] ^ b[j]) < limit, where ^ is bitwise xor.

Rules:
- a and b are sorted in nondecreasing order.
- All array values and limit are nonnegative integers.
- 0 <= len(a), len(b) <= 30000.
- 0 <= a[i], b[j] <= 2^31 - 1.
- 0 <= limit <= 2^31.
- The solution must handle the largest sizes in about one second.
- Return only the integer count.

Worked example:
two_pointer_xor_pair_count_under_limit([1, 2, 3], [1, 2, 3], 2) == 5
The qualifying pairs are (1, 1), (2, 2), (2, 3), (3, 2), and (3, 3).
'''

ENTRY = "two_pointer_xor_pair_count_under_limit"

def brute(a, b, limit):
    count = 0
    for x in a:
        for y in b:
            if (x ^ y) < limit:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([], [1, 2, 3], 10),
        ([1, 2, 3], [], 10),
        ([0], [0], 0),
        ([0], [0], 1),
        ([0], [0], 2),
        ([1], [1], 1),
        ([1], [1], 2),
        ([2**31 - 1], [2**31 - 1], 2**31),
        ([2**31 - 1], [0], 1),
        ([5], [5], 1),
        ([5], [5], 2),
        ([1, 2, 3], [1, 2, 3], 2),
        ([1, 2, 3], [1, 2, 3], 4),
        ([0, 0, 1], [0, 1, 1], 2),
        ([7, 8], [9, 10], 3),
        ([3, 6, 9], [1, 4, 7], 5),
        ([15], [15], 16),
        ([15], [15], 15),
        ([8, 9, 10], [8, 9, 10], 1),
        ([4, 5, 6, 7], [4, 5, 6, 7], 8),
        ([2, 3, 4, 5], [2, 3, 4, 5], 3),
        ([1, 3, 5, 7], [2, 4, 6, 8], 4),
        ([0, 1, 2, 3, 4], [0, 1, 2, 3, 4], 2),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        a = sorted(rng.randint(0, 15) for _ in range(n))
        b = sorted(rng.randint(0, 15) for _ in range(m))
        limit = rng.randint(0, 20)
        tuples.append((a, b, limit))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 30000
        m = 30000
        a = sorted(rng.randint(0, 2**31 - 1) for _ in range(n))
        b = sorted(rng.randint(0, 2**31 - 1) for _ in range(m))
        limit = rng.randint(0, 2**31)
        tuples.append((a, b, limit))
    return tuples
