import random

SPEC = '''
online_isoperimetric_area_under_xor_constraint(n, k, limit)

You are given a binary string of length n, initially all zeros.
An operation chooses a prefix length p in 1..n and toggles the first p bits.
After exactly k operations, some binary strings are reachable.

Define the xor-area of a binary string y of length n as
    area(y) = sum_{i=1}^n i * y_i
where y_i is the i-th bit, 1-indexed.

Return the number of reachable binary strings y of length n such that
    area(y) <= limit.

Input limits:
- 1 <= n <= 2000
- k is an integer with n <= k <= 10^9
- 0 <= limit <= 5000

The solution must handle the largest sizes in about one second.

Worked example:
    online_isoperimetric_area_under_xor_constraint(3, 4, 3)
    returns 3
    The reachable strings with first bit 0 are 000, 001, 010, 011.
    Their xor-areas are 0, 3, 2, 5. The first three are <= 3.
'''

ENTRY = "online_isoperimetric_area_under_xor_constraint"

def brute(n, k, limit):
    reachable = set()
    for seq in __import__("itertools").product(range(1, n + 1), repeat=k):
        y = [0] * n
        for p in seq:
            for i in range(p):
                y[i] ^= 1
        reachable.add(tuple(y))
    count = 0
    for y in reachable:
        area = sum((i + 1) * y[i] for i in range(n))
        if area <= limit:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (1, 1, 0), (1, 1, 1), (1, 2, 0), (1, 2, 5),
        (2, 2, 0), (2, 2, 1), (2, 2, 2),
        (2, 3, 0), (2, 3, 1), (2, 3, 2), (2, 3, 3),
        (3, 3, 0), (3, 3, 1), (3, 3, 2), (3, 3, 3),
        (3, 4, 0), (3, 4, 3), (3, 4, 5),
        (4, 4, 0), (4, 4, 6),
        (4, 5, 1), (4, 5, 2), (4, 5, 3), (4, 5, 6),
        (5, 5, 0), (5, 5, 1), (5, 6, 0),
        (2, 4, 10), (3, 5, 20), (4, 6, 30),
    ]
    return tuples

def gen_large(rng):
    return [
        (2000, 2000, 3000),
        (2000, 2001, 2500),
        (2000, 2002, 4000),
    ]
