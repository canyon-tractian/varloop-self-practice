SPEC = '''count_weight_constrained_words_in_xor_subspace(n, basis, s)

Given n coordinates and a GF(2) linear subspace of GF(2)^n defined by the given basis vectors, count how many vectors in that subspace have exactly s ones.

Arguments:
- n: nonnegative integer, number of coordinates.
- basis: list of n-bit bitmasks representing linearly independent basis vectors. Each basis vector is nonzero.
- s: integer with 0 <= s <= n, the target Hamming weight.

Return value:
- A nonnegative integer: the number of vectors in the span of basis whose Hamming weight equals s.

Rules:
- Vectors are represented as n-bit integers; bit i (0-based from the right) is coordinate i.
- The subspace is the set of all xor combinations of basis vectors.
- Hamming weight is the number of set bits.
- Input size limits: 0 <= n <= 30, 0 <= len(basis) <= 22, 0 <= s <= n.
- The largest tested sizes are n = 30 and len(basis) = 22. A correct solution must handle those sizes in about a second.

Worked example:
count_weight_constrained_words_in_xor_subspace(3, [1, 2], 1)
The basis vectors are 001 and 010, so the subspace is {000, 001, 010, 011}. Exactly two of these vectors have weight 1: 001 and 010. Return 2.
'''

ENTRY = "count_weight_constrained_words_in_xor_subspace"

def brute(n, basis, s):
    rows = []
    for b in basis:
        x = b
        for r in rows:
            p = r.bit_length() - 1
            if (x >> p) & 1:
                x ^= r
        if x:
            rows.append(x)

    total = 0
    for mask in range(1 << n):
        x = mask
        for r in rows:
            p = r.bit_length() - 1
            if (x >> p) & 1:
                x ^= r
        if x == 0 and bin(mask).count('1') == s:
            total += 1
    return total

def gen_small(rng):
    cases = [
        (0, [], 0),
        (1, [1], 0),
        (1, [1], 1),
        (2, [1], 0),
        (2, [1], 1),
        (2, [1], 2),
        (2, [3], 1),
        (2, [3], 2),
        (2, [1, 2], 1),
        (2, [1, 2], 2),
        (3, [1, 2], 1),
        (3, [1, 2], 2),
        (3, [1, 2, 4], 1),
        (3, [1, 2, 4], 3),
        (3, [5, 6], 1),
        (3, [5, 6], 2),
        (4, [1, 2, 4, 8], 2),
        (4, [15], 2),
        (4, [15], 4),
        (4, [9, 10], 1),
        (5, [1, 2, 4, 8, 16], 3),
        (5, [31], 5),
        (5, [31], 4),
        (6, [1, 2, 4, 8, 16, 32], 6),
        (6, [63], 3),
        (6, [63], 6),
    ]

    while len(cases) < 28:
        n = rng.randint(0, 5)
        k = rng.randint(0, n)
        basis = []
        attempts = 0
        while len(basis) < k and attempts < 1000:
            attempts += 1
            x = rng.getrandbits(n) if n > 0 else 0
            for b in basis:
                p = b.bit_length() - 1
                if (x >> p) & 1:
                    x ^= b
            if x:
                basis.append(x)
        if len(basis) != k:
            continue
        s = rng.randint(0, n)
        cases.append((n, basis, s))

    return cases

def gen_large(rng):
    cases = []
    for s in (15, 0, 30):
        n = 30
        k = 22
        basis = []
        attempts = 0
        while len(basis) < k:
            attempts += 1
            if attempts > 1000000:
                raise RuntimeError("could not generate independent basis")
            x = rng.getrandbits(n)
            for b in basis:
                p = b.bit_length() - 1
                if (x >> p) & 1:
                    x ^= b
            if x:
                basis.append(x)
        cases.append((n, basis, s))
    return cases
