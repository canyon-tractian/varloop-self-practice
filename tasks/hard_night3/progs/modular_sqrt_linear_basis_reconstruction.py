import itertools

SPEC = '''
modular_sqrt_linear_basis_reconstruction(target, basis, modulus)

You are given:
- target: a list of n bits, each 0 or 1.
- basis: a list of m vectors, each of length n. Every basis vector has Hamming weight exactly 2, and all basis vectors are distinct. A basis vector is interpreted as the edge between the two coordinates where it has 1s.
- modulus: a nonnegative integer budget.

Compute the bitwise XOR of a subset of the basis vectors. Find a subset whose XOR equals target. The Hamming weight of a reconstruction is the number of basis vectors in the subset. The subset may contain at most modulus basis vectors.

Return a list of 0-based indices of the chosen basis vectors, in increasing order, with minimum possible Hamming weight. If several subsets have the same minimum weight, return the lexicographically smallest index list. If no subset within the budget reconstructs target, return None.

Input limits: 1 <= n <= 32, 0 <= m <= n*(n-1)/2 <= 496, 0 <= modulus <= m. The largest cases have n = 32 and m = 496. A correct solution must handle those cases in about a second.

Worked example:
target = [1, 1, 1, 1]
basis = [
    [1, 1, 0, 0],  # edge (0, 1), index 0
    [1, 0, 1, 0],  # edge (0, 2), index 1
    [1, 0, 0, 1],  # edge (0, 3), index 2
    [0, 1, 1, 0],  # edge (1, 2), index 3
    [0, 1, 0, 1],  # edge (1, 3), index 4
    [0, 0, 1, 1],  # edge (2, 3), index 5
]
modulus = 2

The minimum weight is 2. The lexicographically smallest minimum-weight index list is [0, 5], because edges (0, 1) and (2, 3) have XOR [1, 1, 1, 1]. Return [0, 5].
'''

ENTRY = "modular_sqrt_linear_basis_reconstruction"

def brute(target, basis, modulus):
    n = len(target)
    m = len(basis)
    max_size = min(m, modulus) if modulus >= 0 else -1
    for size in range(0, max_size + 1):
        for combo in itertools.combinations(range(m), size):
            vec = [0] * n
            for idx in combo:
                b = basis[idx]
                for j in range(n):
                    vec[j] ^= b[j]
            if vec == target:
                return list(combo)
    return None

def gen_small(rng):
    tuples = []

    def add_edges(n):
        basis = []
        for i in range(n):
            for j in range(i + 1, n):
                v = [0] * n
                v[i] = 1
                v[j] = 1
                basis.append(v)
        return basis

    tuples.append(([], [], 0))
    tuples.append(([0], [], 0))
    tuples.append(([1], [], 0))
    tuples.append(([1, 1], add_edges(2), 1))
    tuples.append(([1, 0], add_edges(2), 1))
    tuples.append(([1, 1, 1], add_edges(3), 1))
    tuples.append(([1, 1, 0], add_edges(3), 1))
    tuples.append(([1, 1, 1, 1], add_edges(4), 2))
    tuples.append(([1, 1, 1, 1], add_edges(4), 1))
    tuples.append(([0, 0, 0, 0], add_edges(4), 2))
    tuples.append(([0, 0, 0, 0], add_edges(4), 0))
    tuples.append(([1, 1, 0, 0], add_edges(4), 0))
    tuples.append(([1, 1, 0, 0], add_edges(4), 1))

    while len(tuples) < 30:
        n = rng.randint(1, 4)
        target = [rng.randint(0, 1) for _ in range(n)]
        basis = add_edges(n)
        modulus = rng.randint(0, len(basis))
        tuples.append((target, basis, modulus))

    return tuples

def gen_large(rng):
    n = 32
    basis = []
    for i in range(n):
        for j in range(i + 1, n):
            v = [0] * n
            v[i] = 1
            v[j] = 1
            basis.append(v)

    tuples = []
    for mode in range(3):
        target = [rng.randint(0, 1) for _ in range(n)]
        target[0] = 1
        if sum(target) % 2:
            target[-1] ^= 1
        if mode == 0:
            modulus = 0
        elif mode == 1:
            modulus = len(basis)
        else:
            modulus = sum(target) // 2
        tuples.append((target, basis, modulus))
    return tuples
