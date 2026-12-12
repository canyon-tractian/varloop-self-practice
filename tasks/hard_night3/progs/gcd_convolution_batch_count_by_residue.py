import math
import itertools

SPEC = '''
gcd_convolution_batch_count_by_residue(n, max_value, primes, batches)

Count arrays a_1, ..., a_n with each a_i in [1, max_value]. Let g = gcd(a_1, ..., a_n).
For each batch b in batches, check every prime p in primes at the same position j:
    g mod p == b[j].
Return a list of integers, one count per batch, in the same order as batches, each count modulo 1_000_000_007.

Rules:
- n >= 1, max_value >= 1.
- primes is a list of distinct primes.
- batches is a list of tuples of length len(primes); every residue r satisfies 0 <= r < p for its corresponding prime p.
- The gcd of an array is the greatest common divisor of all its entries.
- Return only the counts; do not return arrays.

Input size limits:
- n may be as large as 10^18.
- max_value may be as large as 300.
- len(primes) may be as large as 6.
- len(batches) may be as large as 30.
- A correct solution must handle the largest allowed sizes in about one second.

Worked example:
gcd_convolution_batch_count_by_residue(2, 3, [2], [(1,)]) == [8]
The arrays are chosen from {1, 2, 3}; all 9 arrays have odd gcd except (2, 2), so the count is 8.
'''

ENTRY = "gcd_convolution_batch_count_by_residue"

def brute(n, max_value, primes, batches):
    MOD = 1_000_000_007
    counts = [0] * len(batches)
    for arr in itertools.product(range(1, max_value + 1), repeat=n):
        g = 0
        for x in arr:
            g = math.gcd(g, x)
        for bi, res in enumerate(batches):
            ok = True
            for p, r in zip(primes, res):
                if g % p != r:
                    ok = False
                    break
            if ok:
                counts[bi] += 1
    return [c % MOD for c in counts]

SMALL_CASES = [
    (1, 1, [], [()]),
    (1, 1, [2], [(1,)]),
    (1, 1, [2], [(0,)]),
    (1, 2, [2], [(0,)]),
    (1, 2, [2], [(1,)]),
    (2, 2, [2], [(0,)]),
    (2, 2, [2], [(1,)]),
    (2, 3, [2], [(1,)]),
    (2, 3, [2], [(0,)]),
    (2, 3, [3], [(0,)]),
    (2, 3, [3], [(1,)]),
    (3, 2, [2], [(1,)]),
    (3, 2, [2], [(0,)]),
    (1, 3, [2, 3], [(1, 0)]),
    (1, 3, [2, 3], [(0, 0)]),
    (1, 6, [2, 3], [(0, 0)]),
    (2, 6, [2, 3], [(0, 0)]),
    (2, 6, [2, 3], [(1, 1)]),
    (2, 4, [2], [(0,), (1,)]),
    (2, 4, [2], [(0,), (0,)]),
    (1, 5, [5], [(4,)]),
    (2, 5, [5], [(0,)]),
    (2, 5, [5], [(1,)]),
    (3, 3, [2, 3], [(1, 1)]),
    (2, 3, [2, 3], [(1, 2)]),
    (1, 2, [2], []),
    (2, 2, [], [()]),
]

def gen_small(rng):
    return list(SMALL_CASES)

LARGE_CASES = [
    (10**18, 300, [2, 3, 5, 7, 11, 13],
     [(1, 1, 1, 1, 1, 1), (0, 0, 0, 0, 0, 0), (1, 2, 4, 6, 10, 12)]),
    (10**9, 300, [2, 3, 5, 7, 11],
     [(0, 0, 0, 0, 0), (1, 2, 4, 6, 10)]),
    (10**12, 250, [2, 3, 5, 7],
     [(1, 1, 1, 1), (0, 0, 0, 0), (1, 2, 4, 6)]),
]

def gen_large(rng):
    return list(LARGE_CASES)
