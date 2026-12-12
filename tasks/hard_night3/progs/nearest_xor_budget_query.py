import random
import itertools

SPEC = '''
nearest_xor_budget_query(x, candidates, budget)

All vectors are n-bit masks represented as Python ints. n is inferred as the maximum bit length of x and candidates, at least 1. rank(v) is the position of the least significant set bit of v (rank(0)=n). A selection is a subset of candidates of size at most budget. The cost of a selection is popcount(x XOR (XOR of selected candidates)).

Return a tuple (cost, indices), where indices is the sorted list of 0-based candidate indices. Among all selections achieving the minimal cost, choose the one with minimal total rank; among those, choose the lexicographically smallest sorted index list. The empty selection is allowed and has cost popcount(x), total rank 0, and indices [].

Limits: n <= 64, len(candidates) <= 800, 0 <= budget <= 3. The largest inputs are intended to be solvable in about a second by a good algorithm, while brute-force enumeration is far too slow.

Example: nearest_xor_budget_query(7, [0, 1, 2, 4], 1) == (2, [1]).
'''

ENTRY = "nearest_xor_budget_query"

def brute(x, candidates, budget):
    n = max([x.bit_length()] + [c.bit_length() for c in candidates] + [1])

    def rank(v):
        if v == 0:
            return n
        return (v & -v).bit_length() - 1

    m = len(candidates)
    b = min(budget, m)
    best = None

    for size in range(0, b + 1):
        for idxs in itertools.combinations(range(m), size):
            v = 0
            r = 0
            for i in idxs:
                v ^= candidates[i]
                r += rank(candidates[i])
            c = (x ^ v).bit_count()
            key = (c, r, idxs)
            if best is None or key < best[0]:
                best = (key, list(idxs))

    return (best[0][0], best[1])

def gen_small(rng):
    tuples = [
        (0, [], 0),
        (5, [], 2),
        (0, [0], 1),
        (7, [0, 1, 2, 4], 1),
        (0b101, [0b101], 1),
        (0b110, [0b000, 0b110, 0b011], 1),
        (0b111, [0, 1, 2, 4], 3),
        (0b1111, [0, 1, 2, 4, 8, 15], 2),
        (0b1010, [0b1111, 0b0000], 2),
        (0b0101, [0b0101, 0b1010], 1),
        (0b0011, [0b1100, 0b0011], 1),
        (0b1000, [0b0111, 0b1000], 1),
        (0b0110, [0b1001, 0b0110], 1),
        (0b1100, [0b0011, 0b1100], 1),
        (0b1010, [0b0101, 0b1010], 1),
    ]
    for _ in range(15):
        n = rng.randint(1, 4)
        mask = (1 << n) - 1
        m = rng.randint(0, 4)
        x = rng.randint(0, mask)
        cands = [rng.randint(0, mask) for _ in range(m)]
        budget = rng.randint(0, min(2, m))
        tuples.append((x, cands, budget))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 64
        x = rng.getrandbits(n)
        cands = [rng.getrandbits(n) for _ in range(800)]
        tuples.append((x, cands, 3))
    return tuples
