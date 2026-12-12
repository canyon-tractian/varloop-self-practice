SPEC = '''
bitset_lower_bound_for_lex_kth_integer(k, masks, n)

Return the kth feasible integer in the lexicographic order of n-bit binary strings, equivalently the kth feasible integer in numeric order from 0 to 2^n - 1.

Rules:
- k is a positive integer, the 1-based rank of the desired integer.
- n is a nonnegative integer. Integers are considered as n-bit strings from 0 to 2^n - 1, compared by binary representation from most significant bit to least significant bit.
- masks is a list of nonnegative integers. Every mask has bits only in positions 0 through n - 1.
- An integer x is feasible iff, for every mask m in masks, (x & m) != m. Equivalently, x does not contain any forbidden mask as a submask.
- Return the feasible integer at rank k. If k is not positive, or there are fewer than k feasible integers, return -1.

Input size limits:
- 0 <= n <= 60.
- 0 <= len(masks) <= 64.
- 1 <= k <= 2^n.
- The largest inputs must be handled in about one second.

Worked example:
bitset_lower_bound_for_lex_kth_integer(2, [1], 2)
The n-bit integers are 00, 01, 10, 11. Mask 1 forbids integers containing bit 0, so 01 and 11 are infeasible. Feasible integers in order are 00 and 10. The 2nd feasible integer is 2, so the function returns 2.
'''

ENTRY = "bitset_lower_bound_for_lex_kth_integer"

def brute(k, masks, n):
    if not isinstance(k, int) or k < 1:
        return -1
    if not isinstance(n, int) or n < 0:
        return -1
    size = 1 << n
    rank = 0
    for x in range(size):
        feasible = True
        for m in masks:
            if (x & m) == m:
                feasible = False
                break
        if feasible:
            rank += 1
            if rank == k:
                return x
    return -1

def gen_small(rng):
    return [
        (1, [], 0),
        (2, [], 0),
        (1, [0], 0),
        (1, [], 1),
        (2, [], 1),
        (3, [], 1),
        (1, [0], 1),
        (1, [1], 1),
        (2, [1], 1),
        (1, [], 2),
        (2, [], 2),
        (3, [], 2),
        (4, [], 2),
        (5, [], 2),
        (1, [1], 2),
        (2, [1], 2),
        (3, [1], 2),
        (1, [2], 2),
        (2, [2], 2),
        (3, [2], 2),
        (1, [3], 2),
        (3, [3], 2),
        (4, [3], 2),
        (1, [1, 2], 2),
        (2, [1, 2], 2),
        (1, [1, 2, 3], 2),
        (2, [1, 2, 3], 2),
        (1, [1, 2, 4], 3),
        (2, [1, 2, 4], 3),
        (1, [3], 3),
        (4, [3], 3),
    ]

def gen_large(rng):
    n = 60
    mask = (1 << n) - 1
    return [
        (1, [mask], n),
        ((1 << (n - 1)) + 123, [mask], n),
        ((1 << n) - 1, [mask], n),
    ]
