import random

SPEC = '''
integer_partition_count_by_xor_rank(n, budget)

Count the partitions of the nonnegative integer n whose part-based xor rank is at most budget.

Definitions:
- A partition of n is a nonincreasing tuple of positive integers whose entries sum to n.
- The empty partition of 0 is allowed.
- The part-based xor rank of a partition is the bitwise xor of all of its part sizes. The xor of no parts is 0.
- Return the number of partitions of n whose part-based xor rank is <= budget.

Input limits:
- 0 <= n <= 200
- 0 <= budget <= 255
- Return a nonnegative integer.

Worked example:
- integer_partition_count_by_xor_rank(5, 1) == 3
  The qualifying partitions are (3, 2), (2, 2, 1), and (1, 1, 1, 1, 1).
'''

ENTRY = "integer_partition_count_by_xor_rank"

def brute(n, budget):
    count = 0

    def rec(remaining, max_part, xor):
        nonlocal count
        if remaining == 0:
            if xor <= budget:
                count += 1
            return
        for p in range(min(max_part, remaining), 0, -1):
            rec(remaining - p, p, xor ^ p)

    rec(n, n, 0)
    return count

def gen_small(rng):
    tuples = [
        (0, 0), (0, 5),
        (1, 0), (1, 1),
        (2, 0), (2, 1), (2, 2),
        (3, 0), (3, 1), (3, 2), (3, 3),
        (4, 0), (4, 1), (4, 2), (4, 3), (4, 4),
        (5, 0), (5, 1), (5, 2), (5, 3), (5, 5),
        (6, 1), (6, 2), (6, 3),
        (7, 1), (8, 1),
    ]
    while len(tuples) < 30:
        tuples.append((rng.randint(0, 8), rng.randint(0, 15)))
    return tuples

def gen_large(rng):
    return [(200, 255), (200, 100), (200, 0)]
