import random

SPEC = '''
bitmask_carry_propagation_rank_batch(n, fixed_mask, fixed_value, ks)

Bits are indexed from 0 (least significant bit) to n - 1. An integer x in [0, 2^n) is feasible when:
1. Fixed-bit rule: for every bit j with bit j of fixed_mask equal to 1, bit j of x equals bit j of fixed_value.
2. Carry-propagation rule: for every i with 0 <= i <= n - 3, if bit i of x is 1 and bit i + 1 of x is 1, then bit i + 2 of x must be 1.

Return a list of the same length as ks. For each k in ks, return the kth feasible integer in increasing order, using 1-based ranks. If k is larger than the number of feasible integers, return -1 for that entry.

Input limits: 1 <= n <= 60; 0 <= fixed_mask < 2^n; 0 <= fixed_value < 2^n; ks is a list of at most 100 integers, each between 1 and 10^18. The solution must handle the largest sizes in about one second.

Worked example:
bitmask_carry_propagation_rank_batch(4, 0, 0, [1, 3, 4, 13])
returns [0, 2, 4, -1]
because the feasible integers are 0, 1, 2, 4, 5, 8, 9, 10, 12, 13, 14, 15.
'''

ENTRY = "bitmask_carry_propagation_rank_batch"

def brute(n, fixed_mask, fixed_value, ks):
    def bit(x, i):
        return (x >> i) & 1

    feasible = []
    for x in range(1 << n):
        ok = True
        for j in range(n):
            if ((fixed_mask >> j) & 1) and bit(x, j) != bit(fixed_value, j):
                ok = False
                break
        if not ok:
            continue
        for i in range(0, n - 2):
            if bit(x, i) and bit(x, i + 1) and not bit(x, i + 2):
                ok = False
                break
        if ok:
            feasible.append(x)

    return [feasible[k - 1] if 1 <= k <= len(feasible) else -1 for k in ks]

def gen_small(rng):
    tuples = [
        (1, 0, 0, [1, 2]),
        (1, 1, 1, [1, 2]),
        (1, 1, 0, [1, 2]),
        (2, 0, 0, [1, 2, 3, 4]),
        (2, 3, 3, [1, 2]),
        (2, 3, 2, [1, 2]),
        (3, 0, 0, [1, 2, 3, 4, 5, 6, 7, 8]),
        (3, 7, 7, [1, 2]),
        (3, 7, 3, [1, 2]),
        (3, 0, 0, []),
        (4, 0, 0, [1, 3, 4, 13]),
        (4, 15, 15, [1, 2]),
        (5, 0b01010, 0b01010, [1, 2, 3]),
        (5, 0b11111, 0b01111, [1, 2]),
    ]
    while len(tuples) < 28:
        n = rng.randint(1, 6)
        fixed_mask = rng.getrandbits(n)
        if rng.random() < 0.25:
            fixed_mask = (1 << n) - 1
        fixed_value = rng.getrandbits(n)
        ks = [rng.randint(1, 12) for _ in range(rng.randint(0, 4))]
        if ks and rng.random() < 0.35:
            ks.append(ks[0])
        tuples.append((n, fixed_mask, fixed_value, ks))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 60
        fixed_mask = rng.getrandbits(n) & ~1
        fixed_value = 0
        ks = [1, 2, 10 ** 18]
        tuples.append((n, fixed_mask, fixed_value, ks))
    return tuples
