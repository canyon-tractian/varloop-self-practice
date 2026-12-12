SPEC = '''xor_linear_basis_min_generated_weight(vectors, target)

You are given a list of nonnegative integer vectors and a nonnegative integer target. Each integer is a bitmask over the same bit positions. XOR is bitwise XOR. The vectors are guaranteed to be linearly independent over GF(2). The XOR of the empty selection is 0.

Return the minimum number of vectors whose XOR equals target. If no subset of the vectors has XOR equal to target, return -1.

Input size limits: 0 <= len(vectors) <= 180. Each vector and target has at most 180 bits (bit length at most 180). The vectors are linearly independent. The largest inputs have len(vectors) = 180 and bit length 180; a correct solution must handle all three largest cases in about one second.

Worked example: vectors = [3, 5], target = 6. Since 3 XOR 5 = 6 and target is not equal to either vector, the minimum number is 2. Return 2.'''

ENTRY = "xor_linear_basis_min_generated_weight"

def brute(vectors, target):
    n = len(vectors)
    best = None
    for mask in range(1 << n):
        x = 0
        m = mask
        while m:
            lsb = m & -m
            i = lsb.bit_length() - 1
            x ^= vectors[i]
            m ^= lsb
        if x == target:
            size = bin(mask).count("1")
            if best is None or size < best:
                best = size
    return -1 if best is None else best

def gen_small(rng):
    edge = [
        ([], 0),
        ([], 1),
        ([5], 5),
        ([5], 6),
        ([1, 2], 3),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2], 0),
        ([1, 2], 4),
        ([1, 2, 4], 7),
        ([1, 2, 4], 3),
        ([1, 2, 4], 4),
        ([1, 2, 4], 8),
        ([1, 2, 4], 0),
        ([3, 5], 6),
        ([3, 5], 3),
        ([3, 5], 5),
        ([3, 5], 0),
        ([3, 5], 1),
        ([10, 5], 15),
        ([10, 5], 10),
        ([10, 5], 5),
        ([10, 5], 0),
        ([10, 5], 14),
        ([1, 2, 4, 8], 15),
        ([1, 2, 4, 8], 7),
        ([1, 2, 4, 8], 9),
        ([1, 2, 4, 8], 16),
        ([1, 2, 4, 8], 0),
    ]
    cases = list(edge)
    for _ in range(24):
        n = rng.randint(0, 4)
        chosen = rng.sample(range(4), n)
        vectors = [1 << i for i in chosen]
        target = rng.getrandbits(4)
        cases.append((vectors, target))
    return cases

def gen_large(rng):
    n1 = 120
    vectors1 = [1 << i for i in range(n1)]
    target1 = rng.getrandbits(n1)

    vectors2 = [1 << i for i in range(n1)]
    target2 = (1 << 150) | rng.getrandbits(n1)

    vectors3 = [1 << i for i in range(180)]
    target3 = rng.getrandbits(180)

    return [(vectors1, target1), (vectors2, target2), (vectors3, target3)]
