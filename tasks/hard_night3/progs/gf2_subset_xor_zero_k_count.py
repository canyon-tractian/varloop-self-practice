import random
import itertools

SPEC = '''
gf2_subset_xor_zero_k_count(vectors, k)

Given a list `vectors` of n GF(2) vectors, each of length m, and an integer k, return the number of k-element subsets of `vectors` whose coordinate-wise XOR is the zero vector.

Rules:
- `vectors` is a list of lists of 0/1 integers.
- All vectors have the same length m.
- 0 <= k <= n. If k is outside that range, return 0.
- A k-element subset means a choice of k distinct indices from 0..n-1, counted once.
- The XOR of a subset is computed coordinate-wise over GF(2).
- For k = 0, the empty subset has XOR zero, so return 1.

Input size limits:
- n <= 34
- m <= 30
- 0 <= k <= n
- The three largest tests use n = 34, m = 30, k = 17.
- A correct solution must finish all three largest tests in about one second total.

Worked example:
vectors = [[1, 0], [1, 0], [0, 1]]
k = 2
The only zero-XOR pair is the first two vectors, so the return value is 1.
'''

ENTRY = "gf2_subset_xor_zero_k_count"


def brute(vectors, k):
    n = len(vectors)
    if k < 0 or k > n:
        return 0
    if k == 0:
        return 1

    def xor_vectors(chosen):
        length = len(vectors[0])
        acc = [0] * length
        for idx in chosen:
            v = vectors[idx]
            for i in range(length):
                acc[i] ^= v[i]
        return acc

    count = 0
    for chosen in itertools.combinations(range(n), k):
        if all(bit == 0 for bit in xor_vectors(chosen)):
            count += 1
    return count


def gen_small(rng):
    return [
        ([], 0),
        ([], 1),
        ([[0, 0]], 0),
        ([[0, 0]], 1),
        ([[1, 0]], 1),
        ([[1, 0]], 2),
        ([[1, 0], [1, 0]], 2),
        ([[1, 0], [0, 1]], 2),
        ([[1, 0], [1, 0], [0, 1]], 2),
        ([[1, 0], [1, 0], [0, 1]], 1),
        ([[1, 0], [1, 0], [0, 1]], 3),
        ([[1, 1], [1, 1], [1, 1], [1, 1]], 2),
        ([[1, 1], [1, 1], [1, 1], [1, 1]], 4),
        ([[1, 0], [0, 1], [1, 1]], 3),
        ([[1, 0], [0, 1], [1, 1]], 2),
        ([[0, 0], [1, 1], [1, 1]], 2),
        ([[0, 0], [0, 0], [1, 1]], 2),
        ([[1, 0], [1, 0], [1, 0], [0, 1]], 3),
        ([[1, 0], [1, 0], [0, 1], [0, 1]], 2),
        ([[1, 0], [1, 0], [0, 1], [0, 1]], 4),
        ([[1, 1, 0], [1, 1, 0], [0, 0, 1], [0, 0, 1]], 2),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]], 3),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]], 4),
        ([[1, 0], [0, 1], [1, 1], [0, 0]], 2),
        ([[1, 0], [0, 1], [1, 1], [0, 0]], 4),
        ([[1, 1], [1, 1], [1, 1]], 3),
        ([[1, 1], [1, 1], [1, 1], [1, 1], [1, 1]], 5),
        ([[1, 1], [1, 1], [1, 1], [1, 1], [1, 1]], 4),
        ([[1, 0], [1, 0], [1, 0], [1, 0]], 4),
        ([[1, 0], [1, 0], [1, 0], [1, 0]], 2),
    ]


def gen_large(rng):
    tests = []
    for _ in range(3):
        vectors = [
            [rng.randint(0, 1) for _ in range(30)]
            for _ in range(34)
        ]
        tests.append((vectors, 17))
    return tests
