import random
import itertools

SPEC = '''
min_weighted_xor_basis_augmentation_to_hit_target(dimension, basis, candidates, query)

You are given a GF(2) vector space of dimension `dimension`. Vectors are nonnegative integers below `2 ** dimension`, where bit `i` corresponds to the `i`-th basis direction. XOR of vectors is bitwise XOR.

`basis` is a list of linearly independent vectors that are already available. `candidates` is a list of `(vector, weight)` pairs. `query` is a vector.

You may add any subset of candidate vectors to the available basis. The added vectors may be used together with the original basis. Find the minimum total weight of a subset of candidates such that `query` lies in the span of `basis + chosen candidates`.

Return the minimum total added weight as an integer. If `query` is already in the span of `basis`, return `0`. If no subset of candidates makes `query` in the span, return `None`. Weights are nonnegative integers and may be `0`. Duplicate candidate vectors may appear; choose the cheaper one. Ties only affect which subset is chosen, not the returned weight.

Limits: `1 <= dimension <= 6`; `0 <= len(basis) <= dimension`; `0 <= len(candidates) <= 50`; `0 <= weight <= 10**9`; all vectors are below `2 ** dimension`. A correct solution must handle the largest sizes in about a second.

Worked example:
`min_weighted_xor_basis_augmentation_to_hit_target(2, [], [(1, 3), (2, 4), (3, 10)], 3)`
returns `7`, because adding vectors `1` and `2` spans `3`, with total weight `3 + 4 = 7`.
'''

ENTRY = "min_weighted_xor_basis_augmentation_to_hit_target"


def brute(dimension, basis, candidates, query):
    n = len(candidates)
    best = None
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            vectors = list(basis) + [candidates[i][0] for i in idxs]
            pivots = {}
            for v in vectors:
                x = v
                while x:
                    p = x.bit_length() - 1
                    if p in pivots:
                        x ^= pivots[p]
                    else:
                        pivots[p] = x
                        break
            q = query
            while q:
                p = q.bit_length() - 1
                if p in pivots:
                    q ^= pivots[p]
                else:
                    break
            if q == 0:
                weight = sum(candidates[i][1] for i in idxs)
                if best is None or weight < best:
                    best = weight
                    if best == 0:
                        return 0
    return best


def gen_small(rng):
    cases = [
        (1, [], [(1, 5)], 1),
        (2, [1], [(2, 10)], 1),
        (1, [], [(0, 1)], 1),
        (2, [], [(1, 5), (2, 5), (3, 10)], 3),
        (3, [], [(5, 7)], 5),
        (2, [], [(1, 0), (2, 100)], 3),
        (2, [], [(3, 4)], 3),
        (2, [], [(1, 2), (2, 3), (3, 100)], 3),
        (1, [], [(1, 0)], 1),
        (2, [], [(1, 5), (1, 2)], 1),
        (2, [], [(0, 0)], 0),
        (2, [1, 2], [(3, 9)], 3),
        (2, [1], [(2, 8)], 3),
        (3, [], [(1, 1), (2, 1), (4, 1), (7, 100)], 7),
        (3, [], [(3, 5), (5, 6)], 6),
        (2, [], [(2, 1), (2, 2), (1, 9)], 3),
        (1, [1], [(1, 100)], 0),
        (3, [], [(6, 2), (5, 3), (3, 4)], 7),
        (2, [], [(1, 1), (1, 1), (2, 1)], 3),
        (3, [], [(7, 1)], 7),
    ]
    for _ in range(15):
        d = rng.randint(1, 3)
        n = rng.randint(0, 5)
        basis = []
        candidates = []
        for _ in range(n):
            v = rng.randint(0, (1 << d) - 1)
            w = rng.randint(0, 9)
            candidates.append((v, w))
        query = rng.randint(0, (1 << d) - 1)
        cases.append((d, basis, candidates, query))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        d = 6
        basis = []
        candidates = []
        for i in range(d):
            candidates.append((1 << i, rng.randint(1, 100)))
        while len(candidates) < 50:
            v = rng.randint(1, (1 << d) - 1)
            candidates.append((v, rng.randint(1, 100)))
        query = rng.randint(1, (1 << d) - 1)
        cases.append((d, basis, candidates, query))
    return cases
