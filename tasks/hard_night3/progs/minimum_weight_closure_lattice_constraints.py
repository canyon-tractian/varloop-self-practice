import random

SPEC = '''
minimum_weight_closure_lattice_constraints(n, implications, weights)

Find a minimum-weight upward-closed set in a finite distributive lattice defined by implication constraints.

Arguments:
- n: number of elements, 0 <= n <= 250.
- implications: list of pairs (i, j), meaning "if i is in the set, then j must also be in the set". 0 <= i, j < n. Duplicate pairs may not appear.
- weights: list of n integers, each in [-100, 100].

A set S of indices is upward-closed if, for every implication (i, j), i in S implies j in S. The empty set is always allowed. The weight of S is the sum of weights[i] for i in S.

Return value:
- A tuple (minimum_weight, indices), where indices is the sorted ascending list of indices of a minimum-weight upward-closed set.
- If several minimum-weight upward-closed sets exist, return the one whose sorted index list is lexicographically smallest.

Input size limits:
- n up to 250.
- number of implications up to 4000.
- weights are integers in [-100, 100].
- The solution must handle the largest allowed inputs in about one second.

Worked example:
minimum_weight_closure_lattice_constraints(3, [(0, 1), (1, 2)], [-5, 1, 1])
returns (-3, [0, 1, 2])
because including 0 forces 1 and 2, giving weight -5 + 1 + 1 = -3, which is smaller than the empty set's weight 0.
'''

ENTRY = "minimum_weight_closure_lattice_constraints"


def brute(n, implications, weights):
    best_weight = None
    best_indices = None
    for mask in range(1 << n):
        indices = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for i, j in implications:
            if ((mask >> i) & 1) and not ((mask >> j) & 1):
                ok = False
                break
        if not ok:
            continue
        weight = sum(weights[i] for i in indices)
        if best_weight is None or weight < best_weight or (weight == best_weight and indices < best_indices):
            best_weight = weight
            best_indices = indices
    return (best_weight, best_indices)


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [7]),
        (1, [], [-4]),
        (1, [(0, 0)], [-6]),
        (2, [], [0, 0]),
        (2, [], [0, -1]),
        (2, [(0, 1)], [-5, -1]),
        (2, [(0, 1)], [5, -1]),
        (2, [(0, 1), (1, 0)], [-2, -3]),
        (2, [(0, 1)], [-1, -1]),
        (3, [(0, 1), (1, 2)], [-5, 1, 1]),
        (3, [(0, 1), (0, 2), (1, 2)], [-1, -1, -1]),
        (3, [(0, 1), (1, 2), (2, 0)], [-1, -2, -3]),
        (3, [], [-1, -1, -1]),
        (3, [(0, 1), (1, 2)], [1, 1, 1]),
        (4, [(0, 1), (1, 2), (2, 3)], [10, -1, -1, -1]),
        (4, [(0, 2), (1, 2)], [-5, -5, 10]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [-1, -1, -1, -1, -1]),
        (5, [(0, 4), (1, 4), (2, 4), (3, 4)], [-2, -2, -2, -2, 10]),
        (4, [(0, 1), (0, 2), (1, 2), (2, 3)], [3, -4, -4, -4]),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], [-1, -1, -1, -1]),
        (5, [(0, 2), (1, 2), (2, 4), (3, 4)], [-3, -3, 5, -3, 5]),
        (5, [(0, 1), (0, 2), (0, 3), (0, 4)], [-1, 2, 2, 2, 2]),
        (5, [(0, 4), (1, 3), (2, 4)], [-2, -2, -2, -2, -2]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        possible = [(i, j) for i in range(n) for j in range(n) if i != j]
        rng.shuffle(possible)
        m = rng.randint(0, min(len(possible), 4))
        implications = possible[:m]
        weights = [rng.randint(-3, 3) for _ in range(n)]
        cases.append((n, implications, weights))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        rng.shuffle(pairs)
        implications = pairs[:4000]
        weights = [rng.randint(-50, 50) for _ in range(n)]
        cases.append((n, implications, weights))
    return cases
