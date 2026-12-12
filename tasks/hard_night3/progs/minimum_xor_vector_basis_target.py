SPEC = '''
minimum_xor_vector_basis_target: Given vectors over GF(2), find a minimum-cardinality subset whose xor equals a target vector.

Signature:
    minimum_xor_vector_basis_target(vectors, target)

Arguments:
    vectors: a list of nonnegative integers, each interpreted as a bitmask over 20 bits.
    target: a nonnegative integer bitmask over 20 bits.

Return value:
    The minimum number of vectors from vectors whose bitwise xor equals target.
    Return -1 if no subset of vectors has xor equal to target.
    The empty subset has xor 0 and cardinality 0.

Rules:
    Each vector may be used at most once.
    xor is bitwise xor on the integer bitmasks.
    The answer is the smallest possible subset size, not the number of bits.

Input size limits:
    0 <= len(vectors) <= 150.
    0 <= every vector and target < 2**20.
    A correct solution must handle the largest inputs in about one second.

Worked example:
    vectors = [6, 9, 13]
    target = 15
    6 xor 9 = 15, so the minimum cardinality is 2.
    The vector 13 is not needed.
    Return value: 2
'''

ENTRY = "minimum_xor_vector_basis_target"

def brute(vectors, target):
    n = len(vectors)
    if target == 0:
        return 0
    best = None
    for mask in range(1, 1 << n):
        xor = 0
        count = 0
        for i in range(n):
            if (mask >> i) & 1:
                xor ^= vectors[i]
                count += 1
        if xor == target:
            if best is None or count < best:
                best = count
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([0], 0),
        ([0], 3),
        ([5], 5),
        ([5], 6),
        ([5, 5], 0),
        ([5, 5], 5),
        ([3, 5], 6),
        ([3, 5, 6], 0),
        ([1, 2, 3], 0),
        ([1, 2, 3], 1),
        ([1, 2, 3], 3),
        ([1, 2, 3], 6),
        ([1, 1, 2, 3], 3),
        ([0, 0, 0], 0),
        ([0, 0, 0], 1),
        ([7, 7, 7], 7),
        ([7, 7, 7], 0),
        ([4, 5, 6, 7], 0),
        ([4, 5, 6, 7], 3),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        dim = rng.randint(1, 3)
        vectors = [rng.getrandbits(dim) for _ in range(n)]
        target = rng.getrandbits(dim)
        cases.append((vectors, target))
    return cases

def gen_large(rng):
    vectors1 = [rng.getrandbits(20) for _ in range(150)]
    target1 = vectors1[0] ^ vectors1[1] ^ vectors1[2]
    vectors2 = [rng.getrandbits(20) for _ in range(150)]
    target2 = rng.getrandbits(20)
    vectors3 = [rng.getrandbits(20) for _ in range(150)]
    target3 = 0
    return [(vectors1, target1), (vectors2, target2), (vectors3, target3)]
