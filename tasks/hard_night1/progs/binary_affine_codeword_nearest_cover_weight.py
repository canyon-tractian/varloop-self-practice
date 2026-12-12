SPEC = '''binary_affine_codeword_nearest_cover_weight(columns, target, target_parity)

columns is a list of triples (vector, weight, parity). vector is a length-m binary list of 0/1 integers, weight is a nonnegative integer, and parity is 0 or 1. target is a length-m binary list of 0/1 integers. target_parity is 0 or 1.

Choose a subset S of column indices, using each column at most once, that minimizes the sum of the weights of the chosen columns subject to:
1. the bitwise XOR of the chosen vectors equals target; and
2. the XOR of the chosen parities equals target_parity.

Return the minimum total weight as an integer. Return None if no subset satisfies both constraints. Duplicate columns and zero vectors are allowed.

Input size limits: 1 <= m <= 14, 0 <= len(columns) <= 10000, 0 <= weight <= 1000000, and all vector/target entries and parities are 0 or 1. A correct solution must handle the largest limits in about one second.

Worked example:
columns = [([1, 0], 3, 0), ([0, 1], 2, 1), ([1, 1], 5, 1)]
target = [1, 1]
target_parity = 1
returns 5
because choosing columns 0 and 1 gives vector XOR [1, 1], parity XOR 1, and weight 5; choosing column 2 also gives weight 5.'''

ENTRY = "binary_affine_codeword_nearest_cover_weight"

def brute(columns, target, target_parity):
    n = len(columns)
    m = len(target)
    best = None
    for mask in range(1 << n):
        vec = [0] * m
        par = 0
        total = 0
        for i in range(n):
            if (mask >> i) & 1:
                v, w, p = columns[i]
                for j in range(m):
                    vec[j] ^= v[j]
                par ^= p
                total += w
        if vec == target and par == target_parity:
            if best is None or total < best:
                best = total
    return best

def gen_small(rng):
    tuples = [
        ([], [0], 0),
        ([], [1], 0),
        ([([1], 7, 0)], [1], 0),
        ([([1], 7, 0)], [1], 1),
        ([([1], 7, 1)], [1], 1),
        ([([0], 9, 1)], [0], 1),
        ([([0], 4, 0), ([0], 2, 0)], [0], 0),
        ([([1], 5, 0), ([1], 5, 0)], [1], 0),
        ([([1], 5, 0), ([1], 2, 0)], [1], 0),
        ([([0], 0, 1)], [0], 1),
        ([([1], 3, 0), ([1], 4, 1)], [1], 1),
        ([([1], 1, 0)], [1], 1),
        ([([1, 0], 3, 0), ([0, 1], 2, 1), ([1, 1], 5, 1)], [1, 1], 1),
        ([([0], 3, 1), ([0], 1, 1)], [0], 1),
        ([([1, 1], 8, 0), ([1, 1], 6, 0)], [1, 1], 0),
        ([([1], 2, 0), ([1], 3, 0)], [0], 0),
        ([([1], 2, 1), ([1], 3, 1)], [0], 0),
        ([([0], 10, 1)], [0], 1),
        ([([1], 2, 0), ([0], 9, 1)], [1], 1),
        ([([1], 0, 1)], [1], 1),
        ([([1, 0], 5, 0), ([0, 1], 1, 0)], [1, 0], 0),
        ([([1, 0], 1, 1), ([0, 1], 1, 1)], [1, 1], 0),
        ([([1, 0], 1, 0), ([0, 1], 1, 0)], [1, 1], 1),
        ([([1, 1], 2, 1), ([0, 0], 4, 1)], [1, 1], 0),
        ([([1, 1], 2, 1), ([1, 1], 3, 1)], [0, 0], 0),
    ]
    while len(tuples) < 36:
        m = rng.randint(1, 3)
        n = rng.randint(0, 6)
        cols = []
        for _ in range(n):
            v = [rng.randint(0, 1) for _ in range(m)]
            w = rng.randint(0, 5)
            p = rng.randint(0, 1)
            cols.append((v, w, p))
        target = [rng.randint(0, 1) for _ in range(m)]
        tp = rng.randint(0, 1)
        tuples.append((cols, target, tp))
    return tuples

def gen_large(rng):
    result = []
    m = 14
    n = 10000
    for _ in range(3):
        cols = []
        for _ in range(n):
            v = [rng.randint(0, 1) for _ in range(m)]
            w = rng.randint(0, 20)
            p = rng.randint(0, 1)
            cols.append((v, w, p))
        target = [rng.randint(0, 1) for _ in range(m)]
        tp = rng.randint(0, 1)
        result.append((cols, target, tp))
    return result
