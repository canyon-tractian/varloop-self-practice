import random
import itertools

SPEC = '''
low_popcount_index_recurrence_query(x0, x1, coeff_prev, coeff_prev2, mod, indices, max_weight)

Recurrence modulo a prime:
  x_0 = x0 mod mod
  x_1 = x1 mod mod
  x_n = (coeff_prev * x_{n-1} + coeff_prev2 * x_{n-2}) mod mod   for n >= 2

For each index i in `indices`, in input order, compute its binary Hamming weight popcount(i).
If popcount(i) <= max_weight, append x_i mod mod to the result; otherwise skip it.
Return the list of appended values. Empty `indices` returns [].

Rules:
- `mod` is a prime.
- `indices` contains nonnegative integers.
- `max_weight` is a nonnegative integer.
- Return only plain Python literals: a list of ints.
- Limits: 0 <= i < 2^61, len(indices) <= 200, 0 <= max_weight <= 3, mod <= 10^9 + 7.
- A correct solution must handle the largest sizes in about one second.

Worked example:
low_popcount_index_recurrence_query(1, 2, 1, 1, 7, [0, 1, 2, 3, 4], 1)
returns [1, 2, 3, 1]
because x_0=1, x_1=2, x_2=3, x_3=5, x_4=1 mod 7; indices 0, 1, 2, 4 have popcount <= 1 and index 3 does not.
'''

ENTRY = "low_popcount_index_recurrence_query"

def brute(x0, x1, coeff_prev, coeff_prev2, mod, indices, max_weight):
    if not indices:
        return []
    n = max(indices)
    if n < 0:
        return []
    seq = [0] * (n + 1)
    seq[0] = x0 % mod
    if n >= 1:
        seq[1] = x1 % mod
    for i in range(2, n + 1):
        seq[i] = (coeff_prev * seq[i - 1] + coeff_prev2 * seq[i - 2]) % mod
    out = []
    for i in indices:
        if bin(i).count('1') <= max_weight:
            out.append(seq[i])
    return out

def gen_small(rng):
    fixed = [
        (0, 1, 1, 1, 7, [], 2),
        (0, 1, 1, 1, 7, [0], 0),
        (0, 1, 1, 1, 7, [1], 0),
        (0, 1, 1, 1, 7, [1], 1),
        (1, 2, 1, 1, 7, [2, 3, 4], 1),
        (1, 2, 1, 1, 7, [2, 4, 8], 1),
        (1, 2, 1, 1, 7, [3, 5, 6], 1),
        (2, 3, 2, 1, 13, [0, 1, 2, 3, 4, 5], 2),
        (5, 7, 3, 1, 17, [0, 1, 2, 4, 8, 16], 1),
        (5, 7, 3, 1, 17, [0, 1, 2, 4, 8, 16], 0),
        (1, 1, 1, 1, 101, [0, 1, 2, 3, 4, 5, 6, 7], 2),
        (9, 4, 5, 2, 7, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1),
        (3, 6, 1, 2, 13, [0, 2, 4, 6, 8, 10], 1),
        (4, 5, 2, 3, 101, [0, 1, 3, 5, 7, 9, 15], 1),
        (7, 1, 1, 1, 5, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 2),
        (0, 0, 1, 1, 7, [0, 1, 2, 3, 4, 5, 6, 7], 3),
        (1, 0, 1, 1, 7, [0, 1, 2, 3, 4, 5, 6, 7], 3),
        (2, 2, 1, 1, 7, [0, 1, 2, 3, 4, 5, 6, 7], 3),
        (1, 2, 3, 4, 13, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], 2),
        (6, 1, 2, 2, 17, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 2),
        (8, 3, 1, 3, 101, [0, 1, 2, 4, 8, 16, 32], 1),
        (8, 3, 1, 3, 101, [0, 1, 2, 4, 8, 16, 32], 0),
        (10, 20, 3, 5, 7, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 3),
        (11, 12, 4, 1, 13, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 4),
        (12, 13, 5, 2, 17, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 0),
        (13, 14, 6, 3, 101, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 1),
        (14, 15, 7, 4, 7, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 2),
        (15, 16, 8, 5, 13, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], 3),
    ]
    return list(fixed)

def gen_large(rng):
    powers = [1 << i for i in range(61)]
    pairs = [(1 << i) | (1 << j) for i, j in list(itertools.combinations(range(61), 2))[:80]]
    random_high = [rng.getrandbits(60) for _ in range(20)]
    indices = powers + pairs + random_high
    return [
        (5, 7, 3, 2, 1000000007, indices, 2),
        (1, 1, 1, 1, 1000000007, indices, 1),
        (123, 456, 7, 5, 1000000007, indices, 3),
    ]
