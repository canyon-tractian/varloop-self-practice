import itertools

SPEC = '''
count_subsets_xor_zero_and_size_mod_three(vectors)

Given a multiset of vectors over GF(2), represented as nonnegative integer bitmasks, count the subsets of the given items whose bitwise XOR is zero and whose cardinality is congruent to zero modulo three.

Rules:
- vectors is a list of integers. Each integer is a vector over GF(2), using bits 0 through 16.
- Duplicate vectors are distinct items and may be selected independently.
- The empty subset is a valid subset of size 0 and XOR 0.
- Count every subset by positions, not only distinct vector multisets.
- Return a Python integer.

Input size limits:
- 0 <= len(vectors) <= 150.
- 0 <= each vector < 2**17.
- The largest inputs must be handled in about one second.

Worked example:
vectors = [1, 1, 0]
The qualifying subsets are the empty set and the set containing all three vectors, so the return value is 2.
'''

ENTRY = "count_subsets_xor_zero_and_size_mod_three"

def brute(vectors):
    n = len(vectors)
    total = 0
    for size in range(n + 1):
        if size % 3 != 0:
            continue
        for idxs in itertools.combinations(range(n), size):
            x = 0
            for i in idxs:
                x ^= vectors[i]
            if x == 0:
                total += 1
    return total

def gen_small(rng):
    cases = [
        [],
        [0],
        [1],
        [0, 0],
        [1, 1],
        [1, 1, 0],
        [1, 2, 3],
        [5, 5, 5],
        [0, 0, 0, 0],
        [1, 2, 1, 2],
        [7, 7, 7, 7, 7],
        [3, 6, 5, 1],
        [0, 1, 2, 3, 4, 5],
        [9, 9, 9, 9, 9, 9, 9],
        [0, 0, 1, 1, 2, 2, 3, 3],
        [4, 4, 4, 4],
        [2, 3, 1, 0],
        [8, 8, 8],
        [0, 1, 1, 0, 2, 2],
        [1, 1, 1, 1, 1, 1],
        [2, 2, 2, 2, 2, 2, 2],
        [3, 3, 3, 3, 3, 3, 3, 3],
        [0, 0, 0, 1, 1, 1, 2, 2, 2],
        [1, 2, 3, 4, 5, 6, 7],
        [15, 15, 15, 15, 15, 15, 15, 15],
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        d = rng.randint(1, 3)
        mask = (1 << d) - 1
        cases.append([rng.randint(0, mask) for _ in range(n)])
    return [(case,) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        d = 17
        mask = (1 << d) - 1
        cases.append([rng.randint(0, mask) for _ in range(n)])
    return [(case,) for case in cases]
