SPEC = '''Task: minimum_depth_xor_basis_rewrite(basis, target)

Given a list of nonzero integer basis vectors and a nonnegative integer target, find a rewrite of target using each basis vector at most once. A rewrite is a subset of basis indices whose XOR equals target.

Define depth(v) = v.bit_length().

Return a tuple (count, total_depth, indices), where indices are the chosen 0-based basis indices in increasing order, count is the number of chosen vectors, and total_depth is the sum of depth(basis[i]) over chosen indices.

Optimization order:
1. Minimize count.
2. Among rewrites with the same count, minimize total_depth.
3. Among still-tied rewrites, choose the lexicographically smaller sorted indices tuple.

If no subset of basis vectors XORs to target, return (None, None, []).

Limits: 0 <= len(basis) <= 48, 0 <= target < 2^64, and every basis vector is nonzero and < 2^64. A correct solution must handle the largest inputs in about a second.

Worked example: minimum_depth_xor_basis_rewrite([5, 3], 6) == (2, 5, [0, 1]), because 5 ^ 3 == 6, depth(5) == 3, depth(3) == 2, and 3 + 2 == 5.'''

ENTRY = "minimum_depth_xor_basis_rewrite"

def brute(basis, target):
    n = len(basis)
    best = None

    if target == 0:
        best = ((0, 0, ()), [])

    for mask in range(1, 1 << n):
        x = 0
        depth = 0
        idxs = []
        for i in range(n):
            if (mask >> i) & 1:
                x ^= basis[i]
                depth += basis[i].bit_length()
                idxs.append(i)
        if x == target:
            key = (len(idxs), depth, tuple(idxs))
            if best is None or key < best[0]:
                best = (key, idxs)

    if best is None:
        return (None, None, [])
    key, idxs = best
    return (key[0], key[1], idxs)

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([1], 0),
        ([1], 1),
        ([1], 2),
        ([2], 2),
        ([1, 2], 3),
        ([1, 2], 0),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2, 3], 0),
        ([1, 2, 3], 3),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 7),
        ([4, 5, 6, 7], 0),
        ([4, 5, 6, 7], 7),
        ([4, 5, 6, 7], 1),
        ([8, 9, 10, 11, 12], 0),
        ([8, 9, 10, 11, 12], 31),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        basis = [rng.randint(1, 15) for _ in range(n)]
        target = rng.randint(0, 15)
        cases.append((basis, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 48
        positions = rng.sample(range(1, 64), n)
        basis = []
        for p in positions:
            lower = rng.getrandbits(p)
            basis.append((1 << p) | lower)
        target = 0
        for v in basis:
            if rng.random() < 0.5:
                target ^= v
        if target == 0:
            target = basis[0]
        cases.append((basis, target))
    return cases
