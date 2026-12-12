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
minimum_xor_partition_balanced_budget(a, B)

Input:
- a: a list of n nonnegative integers.
- B: a nonnegative integer budget.

Task:
Partition the sequence a into one or more contiguous nonempty groups. Every element must be used exactly once.
A group is xor-balanced if the bitwise xor of its elements is 0.
The penalty of a group is the maximum element in that group.
The total penalty is the sum of the penalties of all groups.
The number of groups must be at most B.
Return the minimum possible total penalty. If no valid partition exists, return -1.

Limits:
- 0 <= n <= 400
- 0 <= B <= 15
- 0 <= a[i] <= 10**9
- A correct solution must handle the largest inputs in about one second.

Worked example:
minimum_xor_partition_balanced_budget([2, 2, 3, 3, 5, 5], 2) == 5
Reason: the whole array has xor 0 and maximum 5, so one group is valid with penalty 5. No partition can have total penalty below 5 because the element 5 must be in some group whose penalty is at least 5.
'''

ENTRY = "minimum_xor_partition_balanced_budget"

def brute(a, B):
    n = len(a)
    if B < 0:
        return -1
    if n == 0:
        return 0

    best = None

    def rec(start, groups_used, penalty):
        nonlocal best
        if start == n:
            if groups_used <= B:
                if best is None or penalty < best:
                    best = penalty
            return
        if groups_used >= B:
            return
        x = 0
        m = 0
        for end in range(start, n):
            x ^= a[end]
            if a[end] > m:
                m = a[end]
            if x == 0:
                rec(end + 1, groups_used + 1, penalty + m)

    rec(0, 0, 0)
    return -1 if best is None else best

def gen_small(rng):
    return [
        ([], 0),
        ([], 7),
        ([0], 1),
        ([0], 0),
        ([5], 1),
        ([0, 0], 1),
        ([1, 1], 1),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([4, 4, 7, 7], 2),
        ([8, 8, 8, 8], 2),
        ([1, 1, 2, 2, 3, 3], 2),
        ([9, 9, 9, 9, 9, 9], 3),
        ([0, 5, 0, 5], 2),
        ([2, 3, 1], 1),
        ([5, 5, 1, 1, 2, 2], 2),
        ([6, 6, 6, 6], 1),
        ([10, 10, 20, 20], 2),
        ([7, 7, 7, 7, 7, 7, 7, 7], 4),
        ([3, 3, 3, 3, 4, 4], 2),
        ([1, 2, 3, 4, 7], 1),
        ([2, 2, 3, 3, 5, 5], 2),
        ([1, 1, 1, 1, 2, 2], 1),
        ([3, 1, 2, 3, 1, 2], 2),
        ([0, 0, 0, 0, 0], 5),
        ([11, 11, 12, 12, 13, 13], 6),
        ([1, 2, 3, 4, 5, 6, 7], 1),
        ([15, 15, 14, 14, 13, 13, 12, 12], 3),
    ]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        B = 10
        a = []
        for _ in range(B):
            block = []
            for _ in range(20):
                v = rng.randint(0, 50)
                block.append(v)
                block.append(v)
            rng.shuffle(block)
            a.extend(block)
        tuples.append((a, B))
    return tuples
