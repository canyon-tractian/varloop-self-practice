import itertools

SPEC = '''
bitset_xor_subgroup_cover_check(n, generators, targets, max_terms)

You are given n (1 <= n <= 24), a list of m generator vectors (0 <= m <= 40), each an integer bitmask in [0, 2**n - 1], a list of k target vectors (0 <= k <= 64), each an integer bitmask in [0, 2**n - 1], and max_terms (0 <= max_terms <= 12).

A target is reachable iff it can be written as the XOR of at most max_terms distinct generator vectors (each generator may be used at most once). The XOR of the empty set is 0.

Return a list of length k, one entry per target in the same order. For a reachable target return the list of 0-based generator indices whose XOR equals the target. If several index lists work, return the one with the fewest indices; among those, the lexicographically smallest list. For an unreachable target return None.

Input size limits: n <= 24, m <= 40, k <= 64, max_terms <= 12. The solution must handle the largest sizes in about a second.

Worked example:
bitset_xor_subgroup_cover_check(3, [1, 2], [3, 4], 2)
returns [[0, 1], None]
because 1 XOR 2 = 3, while 4 is not in the span of {1, 2}.
'''

ENTRY = "bitset_xor_subgroup_cover_check"

def brute(n, generators, targets, max_terms):
    m = len(generators)
    best = {}
    limit = min(max_terms, m)
    for size in range(0, limit + 1):
        for idxs in itertools.combinations(range(m), size):
            value = 0
            for i in idxs:
                value ^= generators[i]
            if value not in best:
                best[value] = list(idxs)
    return [best.get(t) for t in targets]

def gen_small(rng):
    tuples = [
        (1, [], [], 0),
        (1, [], [0], 0),
        (1, [], [1], 0),
        (1, [0], [0], 1),
        (1, [1], [1], 0),
        (1, [1], [1], 1),
        (1, [1], [1], 2),
        (2, [1, 2], [3], 2),
        (2, [1, 2], [3], 1),
        (2, [1, 2], [3], 0),
        (2, [1, 1], [0], 2),
        (2, [1, 1], [1], 2),
        (3, [1, 2, 4], [7], 3),
        (3, [1, 2, 4], [7], 2),
        (3, [5, 6], [3], 2),
        (3, [5, 6], [7], 2),
        (4, [0b1111], [0b1111], 1),
        (4, [0b1111], [0b1111], 0),
        (4, [0b1111, 0b1111], [0], 2),
        (4, [0b1111, 0b1111], [0b1111], 2),
        (5, [1, 2, 4, 8, 16], [31], 5),
        (5, [1, 2, 4, 8, 16], [31], 4),
        (5, [1, 2, 4, 8, 16], [31], 6),
        (6, [0b101010, 0b010101], [0b111111], 2),
        (6, [0b101010, 0b010101], [0b000000], 2),
        (7, [0b1000000, 0b0100000, 0b0010000, 0b0001000, 0b0000100, 0b0000010, 0b0000001], [0b1111111], 7),
        (7, [0b1000000, 0b0100000, 0b0010000, 0b0001000, 0b0000100, 0b0000010, 0b0000001], [0b1111111], 6),
    ]
    for _ in range(10):
        n = rng.randint(1, 4)
        m = rng.randint(0, 4)
        k = rng.randint(0, 4)
        max_terms = rng.randint(0, 3)
        generators = [rng.randint(0, (1 << n) - 1) for _ in range(m)]
        targets = [rng.randint(0, (1 << n) - 1) for _ in range(k)]
        tuples.append((n, generators, targets, max_terms))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 24
        m = 40
        k = 64
        max_terms = 12
        generators = [1 << i for i in range(12)]
        for _ in range(m - 12):
            mask = 0
            for i in range(12):
                if rng.random() < 0.5:
                    mask |= (1 << i)
            generators.append(mask)
        targets = []
        for j in range(k):
            mask = 0
            for i in range(12):
                if rng.random() < 0.5:
                    mask |= (1 << i)
            if j % 2 == 1:
                mask |= (1 << rng.choice([12, 23]))
            targets.append(mask)
        tuples.append((n, generators, targets, max_terms))
    return tuples
