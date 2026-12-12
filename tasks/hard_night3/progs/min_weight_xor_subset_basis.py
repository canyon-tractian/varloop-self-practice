import itertools

SPEC = '''
min_weight_xor_subset_basis(vectors, weights, target)

You are given m vectors over GF(2), each encoded as a nonnegative integer bitmask of n bits, and a target encoded as an n-bit bitmask. Each vector has a nonnegative integer weight. Choose any subset of the vectors whose XOR equals target, minimizing the sum of the chosen weights. The empty subset is allowed: its XOR is 0 and its weight is 0.

Return the minimum total weight as an integer, or -1 if no subset has XOR equal to target.

Input limits: n <= 13, m <= 2500, weights are integers from 0 to 10**9, and target is an n-bit mask. The solution must handle the largest sizes in about a second.

Worked example:
vectors = [3, 5]
weights = [3, 4]
target = 6
Return 7, because 3 XOR 5 = 6 and the only subset with XOR 6 is {3, 5}, with weight 3 + 4 = 7.
'''

ENTRY = "min_weight_xor_subset_basis"


def brute(vectors, weights, target):
    best = None
    for bits in itertools.product([0, 1], repeat=len(vectors)):
        x = 0
        w = 0
        for bit, vec, wt in zip(bits, vectors, weights):
            if bit:
                x ^= vec
                w += wt
        if x == target:
            if best is None or w < best:
                best = w
    return -1 if best is None else best


def gen_small(rng):
    cases = []
    for _ in range(30):
        n = rng.randint(1, 3)
        m = rng.randint(0, 6)
        vectors = [rng.randint(0, (1 << n) - 1) for _ in range(m)]
        weights = [rng.randint(0, 20) for _ in range(m)]
        target = rng.randint(0, (1 << n) - 1)
        cases.append((vectors, weights, target))

    cases.extend([
        ([], [], 0),
        ([], [], 1),
        ([0], [9], 0),
        ([0], [9], 1),
        ([5], [3], 5),
        ([5], [3], 6),
        ([1, 2], [10, 20], 3),
        ([1, 2, 3], [5, 2, 3], 1),
        ([7], [10 ** 9], 7),
        ([1], [0], 1),
        ([1, 1], [4, 9], 1),
        ([2, 3, 1], [1, 1, 1], 0),
        ([4, 5, 1], [2, 3, 4], 0),
        ([6, 3, 5], [8, 1, 2], 4),
        ([0, 0, 0], [5, 6, 7], 0),
    ])
    return cases


def gen_large(rng):
    n = 13
    m = 2500
    cases = []
    for _ in range(3):
        vectors = [rng.randint(0, (1 << n) - 1) for _ in range(m)]
        weights = [rng.randint(1, 10 ** 6) for _ in range(m)]
        target = 0
        for vec in vectors[:4]:
            target ^= vec
        if target == 0:
            vectors[0] = 1
            target = 1
        cases.append((vectors, weights, target))
    return cases
