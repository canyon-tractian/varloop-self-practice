import random

SPEC = '''
online_binary_basis_rank_update(values: list[int]) -> list[int]

Maintain an online xor basis as values are inserted one at a time. For each insertion, append the rank of the xor span of all values inserted so far to the output list.

Rules:
- values is a list of integers.
- Each value is in the range 0 <= value < 2^18.
- The list length n satisfies 0 <= n <= 150000.
- Return a list of n integers: after inserting values[i], the rank of the span over values[0..i] over GF(2).
- The solution must handle the largest sizes in about a second.

Worked example:
values = [1, 2, 3, 0, 4]
output = [1, 2, 2, 2, 3]
'''

ENTRY = "online_binary_basis_rank_update"

def brute(values):
    inserted = []
    ranks = []
    for v in values:
        inserted.append(v)
        basis = {}
        rank = 0
        for x in inserted:
            y = x
            while y:
                p = y.bit_length() - 1
                if p in basis:
                    y ^= basis[p]
                else:
                    basis[p] = y
                    rank += 1
                    break
        ranks.append(rank)
    return ranks

def gen_small(rng):
    return [
        ([],),
        ([0],),
        ([1],),
        ([0, 0, 0],),
        ([1, 1, 1],),
        ([1, 2, 3],),
        ([1, 2, 3, 4],),
        ([5, 5, 3, 3],),
        ([7, 6, 5, 4, 3, 2, 1, 0],),
        ([8, 9, 10, 11],),
        ([0, 1, 0, 2, 0, 3],),
        ([15, 14, 13, 12],),
        ([1, 3, 5, 7, 9, 11, 13, 15],),
        ([2, 3, 1, 0],),
        ([4, 4, 4, 4, 4],),
        ([6, 3, 5, 7],),
        ([1, 1, 2, 2, 3, 3],),
        ([0, 0, 1, 1, 2, 2],),
        ([9, 9, 8, 8, 7, 7],),
        ([0, 1, 2, 3, 4, 5, 6, 7],),
        ([3, 6, 5, 10, 12, 15],),
        ([1, 4, 8, 16],),
        ([2, 6, 12, 24],),
        ([1, 2, 4, 8, 16, 32],),
        ([0, 1, 4, 8, 16, 32, 64],),
    ]

def gen_large(rng):
    tuples = []
    for _ in range(3):
        values = [rng.randint(0, (1 << 18) - 1) for _ in range(150000)]
        tuples.append((values,))
    return tuples
