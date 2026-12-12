import random

SPEC = '''
min_sparse_xor_combination_witness

Signature:
    min_sparse_xor_combination_witness(basis, target)

Input:
    - basis is a list of m vectors over GF(2). Each basis vector has length n and Hamming weight exactly 2.
    - target is a list of length n over GF(2).
    - n is between 2 and 100. m is between 0 and 3000.
    - Duplicate basis vectors are allowed.

Output:
    - Return a list c of length m over GF(2), where c[i] = 1 means basis vector i is included.
    - The xor of the included basis vectors must equal target.
    - Among all such c, return the one with minimum Hamming weight sum(c).
    - If several c have the same minimum weight, return the lexicographically smallest c as a list of 0/1 values, comparing c[0] first.
    - If no such c exists, return None.

Limits:
    - The solution must handle the largest allowed inputs in about one second.
    - Brute-force subset enumeration is not acceptable for the large cases.

Worked example:
    basis = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    target = [1, 1, 0]
    return [1, 0, 0]
    because basis[0] xor target = [0, 0, 0], and no weight-0 vector works.
'''

ENTRY = "min_sparse_xor_combination_witness"


def brute(basis, target):
    m = len(basis)
    n = len(target)
    best_weight = None
    best_c = None
    for mask in range(1 << m):
        c = [(mask >> i) & 1 for i in range(m)]
        acc = [0] * n
        for i, b in enumerate(basis):
            if c[i]:
                for j in range(n):
                    acc[j] ^= b[j]
        if acc == target:
            weight = sum(c)
            if best_weight is None or weight < best_weight or (weight == best_weight and c < best_c):
                best_weight = weight
                best_c = c
    return best_c


def gen_small(rng):
    tuples = [
        ([], [0, 0, 0]),
        ([], [1, 0, 0]),
        ([[1, 1, 0]], [1, 1, 0]),
        ([[1, 1, 0]], [0, 0, 0]),
        ([[1, 1, 0]], [1, 0, 0]),
        ([[1, 1]], [1, 1]),
        ([[1, 1]], [0, 0]),
        ([[1, 1]], [1, 0]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [1, 1, 1]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [1, 1, 0]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [0, 0, 0]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [1, 0, 1]),
        ([[1, 1], [1, 1]], [1, 1]),
        ([[1, 1], [1, 1]], [0, 0]),
        ([[1, 1], [1, 1]], [1, 0]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [1, 0, 0]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [0, 1, 1]),
        ([[1, 1, 0, 0], [1, 0, 1, 0], [1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 0, 1], [0, 0, 1, 1]], [1, 1, 1, 1]),
        ([[1, 1, 0, 0]], [1, 0, 0, 0]),
        ([[1, 1, 0, 0], [1, 1, 0, 0]], [0, 0, 0, 0]),
    ]
    for _ in range(18):
        n = rng.choice([2, 3, 4])
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = rng.randint(0, min(5, len(edges)))
        chosen = rng.sample(edges, m)
        basis = [[1 if k in edge else 0 for k in range(n)] for edge in chosen]
        target = [rng.randint(0, 1) for _ in range(n)]
        if rng.random() < 0.5 and sum(target) % 2:
            target[0] ^= 1
        tuples.append((basis, target))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 100
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = 3000
        chosen = rng.sample(edges, m)
        basis = [[1 if k in edge else 0 for k in range(n)] for edge in chosen]
        target = [0] * n
        for idx in rng.sample(range(m), 10):
            for j in range(n):
                target[j] ^= basis[idx][j]
        tuples.append((basis, target))
    return tuples
