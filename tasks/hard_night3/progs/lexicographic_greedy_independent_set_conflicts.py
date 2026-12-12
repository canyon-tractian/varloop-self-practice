import random
import itertools

SPEC = '''
lexicographic_greedy_independent_set_conflicts(n, weights, conflicts)

Given n vertices 0, 1, ..., n-1 in fixed order, integer vertex weights, and forbidden conflict pairs, find a maximum-weight independent set.

Rules:
- weights has length n and every weight is a nonnegative integer.
- conflicts is a list of unordered pairs (i, j) with 0 <= i < j < n. In this problem every conflict is an adjacent pair (i, i + 1).
- An independent set selects vertices such that no conflict pair is selected together.
- Among all maximum-weight independent sets, return the lexicographically smallest binary string of length n, where 0 is preferred to 1 and comparison is left-to-right.
- Return a list of n integers, each 0 or 1.

Input size limits:
- 0 <= n <= 5000.
- weights are nonnegative integers up to 10^9.
- conflicts is a subset of the adjacent pairs (i, i + 1).
- A correct solution must handle the largest sizes in about one second.

Worked example:
lexicographic_greedy_independent_set_conflicts(4, [5, 1, 4, 1], [(0, 1), (1, 2), (2, 3)])
returns [1, 0, 1, 0]
because the maximum weight is 9, achieved by selecting vertices 0 and 2.
'''

ENTRY = "lexicographic_greedy_independent_set_conflicts"


def brute(n, weights, conflicts):
    conflict_set = {tuple(sorted(pair)) for pair in conflicts}
    best_weight = None
    best_bits = None
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            idx_set = set(idxs)
            valid = True
            for i, j in conflict_set:
                if i in idx_set and j in idx_set:
                    valid = False
                    break
            if not valid:
                continue
            bits = [0] * n
            for i in idxs:
                bits[i] = 1
            weight = sum(weights[i] for i in idxs)
            if (
                best_weight is None
                or weight > best_weight
                or (weight == best_weight and bits < best_bits)
            ):
                best_weight = weight
                best_bits = bits
    return best_bits


def gen_small(rng):
    tuples = [
        (0, [], []),
        (1, [7], []),
        (1, [0], []),
        (2, [3, 4], [(0, 1)]),
        (2, [3, 4], []),
        (3, [1, 2, 1], [(0, 1), (1, 2)]),
        (3, [2, 1, 2], [(0, 1), (1, 2)]),
        (4, [5, 1, 4, 1], [(0, 1), (1, 2), (2, 3)]),
        (4, [2, 2, 2, 2], [(0, 1), (2, 3)]),
        (5, [3, 0, 3, 0, 3], [(0, 1), (1, 2), (2, 3), (3, 4)]),
        (5, [1, 2, 3, 4, 5], [(0, 1), (2, 3)]),
        (6, [0, 0, 0, 0, 0, 0], [(0, 1), (2, 3), (4, 5)]),
        (6, [9, 0, 9, 0, 9, 0], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)]),
        (7, [1, 1, 1, 1, 1, 1, 1], [(0, 1), (2, 3), (4, 5)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 8)
        weights = [rng.randint(0, 5) for _ in range(n)]
        conflicts = []
        for i in range(n - 1):
            if rng.random() < 0.5:
                conflicts.append((i, i + 1))
        tuples.append((n, weights, conflicts))
    return tuples


def gen_large(rng):
    result = []
    for kind in range(3):
        n = 5000
        weights = [rng.randint(0, 10 ** 9) for _ in range(n)]
        if kind == 0:
            conflicts = [(i, i + 1) for i in range(n - 1)]
        elif kind == 1:
            conflicts = [(i, i + 1) for i in range(0, n - 1, 2)]
        else:
            conflicts = []
        result.append((n, weights, conflicts))
    return result
