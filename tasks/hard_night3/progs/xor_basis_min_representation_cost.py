import random
import itertools

SPEC = '''
xor_basis_min_representation_cost(vectors, weights, target)

vectors is a list of integers, each an n-bit vector represented as a bitmask.
weights is a list of nonnegative integers with the same length as vectors.
target is an n-bit integer.

Return the minimum sum of weights of a subset of vectors whose bitwise xor equals target.
If no subset has xor equal to target, return None.
The empty subset is allowed and has xor 0 and weight 0.

Input size limits: 1 <= n <= 17, 0 <= len(vectors) <= 70, 0 <= weights[i] <= 1000, and target is n-bit.
A solution must handle the largest allowed inputs in about one second.

Worked example:
vectors = [3, 5]
weights = [2, 3]
target = 6
xor(3, 5) = 6, so the answer is 2 + 3 = 5.
'''

ENTRY = "xor_basis_min_representation_cost"

def brute(vectors, weights, target):
    best = None
    m = len(vectors)
    for size in range(m + 1):
        for combo in itertools.combinations(range(m), size):
            xor_value = 0
            cost = 0
            for i in combo:
                xor_value ^= vectors[i]
                cost += weights[i]
            if xor_value == target:
                if best is None or cost < best:
                    best = cost
    return best

def gen_small(rng):
    cases = [
        ([], [], 0),
        ([0], [5], 0),
        ([5], [3], 5),
        ([5], [3], 6),
        ([3, 5], [2, 3], 6),
        ([3, 5], [2, 3], 0),
        ([3, 3], [4, 7], 0),
        ([1, 2, 3], [1, 1, 1], 0),
        ([1, 2], [0, 0], 3),
        ([1, 2], [5, 5], 3),
        ([1, 2, 3], [1, 2, 3], 0),
        ([4, 5, 1], [2, 2, 2], 0),
        ([1, 1, 1], [1, 1, 1], 1),
        ([1, 1, 1], [1, 1, 1], 0),
        ([1, 2, 3, 3], [0, 0, 0, 0], 3),
        ([7, 6, 5, 4], [9, 8, 7, 6], 0),
        ([15], [1000], 15),
        ([15], [1000], 14),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 4)
        pool = rng.randint(0, 6)
        vectors = [rng.getrandbits(n) for _ in range(pool)]
        weights = [rng.randint(0, 5) for _ in range(pool)]
        target = rng.getrandbits(n)
        cases.append((vectors, weights, target))
    return cases

def gen_large(rng):
    cases = []
    n = 17
    pool = 70
    for _ in range(3):
        vectors = [rng.getrandbits(n) for _ in range(pool)]
        weights = [rng.randint(1, 30) for _ in range(pool)]
        k = rng.randint(1, 10)
        target = 0
        for i in rng.sample(range(pool), k):
            target ^= vectors[i]
        cases.append((vectors, weights, target))
    return cases
