import random
import itertools

SPEC = '''
lex_rank_under_weighted_precedence(weights, target, constraints)

Items are 0..n-1. weights[i] is the integer weight of item i. target is a permutation of range(n). constraints is a list of pairs (i, j) meaning item i must appear before item j in every feasible sequence. The constraints are acyclic.

A feasible sequence is a permutation p of range(n) such that for every constraint (i, j), position(p, i) < position(p, j).

Order feasible sequences lexicographically by the sequence of weights of the items in the sequence. If two sequences have the same weight sequence, order them by the sequence of item indices.

Return the 0-based lexicographic rank of target among all feasible sequences. If target is not feasible, return -1.

Input size limits: n <= 18. weights are integers. constraints contain distinct index pairs. A solution must handle n = 18 in about one second.

Worked example:
weights = [1, 2, 3]
target = [2, 0, 1]
constraints = []
returns 4
'''

ENTRY = "lex_rank_under_weighted_precedence"

def brute(weights, target, constraints):
    n = len(weights)
    cons = [tuple(c) for c in constraints]

    def feasible(p):
        pos = [0] * n
        for idx, item in enumerate(p):
            pos[item] = idx
        for i, j in cons:
            if pos[i] >= pos[j]:
                return False
        return True

    def key(p):
        return (tuple(weights[i] for i in p), tuple(p))

    if sorted(target) != list(range(n)):
        return -1
    if not feasible(target):
        return -1

    target_key = key(target)
    rank = 0
    for p in itertools.permutations(range(n)):
        if not feasible(p):
            continue
        if key(p) < target_key:
            rank += 1
    return rank

def gen_small(rng):
    tuples = []
    tuples.append(([], [], []))
    tuples.append(([7], [0], []))
    tuples.append(([1, 2], [0, 1], []))
    tuples.append(([1, 2], [1, 0], []))
    tuples.append(([5, 5], [0, 1], []))
    tuples.append(([5, 5], [1, 0], []))
    tuples.append(([1, 2, 3], [0, 1, 2], []))
    tuples.append(([1, 2, 3], [2, 0, 1], []))
    tuples.append(([1, 2, 3], [2, 0, 1], [(0, 2)]))
    tuples.append(([1, 2, 3], [0, 2, 1], [(0, 2)]))
    tuples.append(([3, 2, 1], [0, 1, 2], [(0, 1), (1, 2)]))
    tuples.append(([3, 2, 1], [2, 1, 0], [(0, 1), (1, 2)]))
    tuples.append(([2, 2, 1], [2, 0, 1], []))
    tuples.append(([2, 2, 1], [0, 1, 2], []))
    tuples.append(([1, 1, 2], [0, 1, 2], []))
    tuples.append(([1, 1, 2], [1, 0, 2], []))
    tuples.append(([4, 1, 3, 2], [1, 3, 2, 0], [(0, 2), (1, 3)]))

    for _ in range(40):
        n = rng.randint(0, 6)
        weights = [rng.randint(0, 2) for _ in range(n)]
        order = list(range(n))
        rng.shuffle(order)
        cons = []
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < 0.25:
                    cons.append((order[a], order[b]))
        target = list(order)
        if n >= 2 and rng.random() < 0.25:
            target[0], target[1] = target[1], target[0]
        tuples.append((weights, target, cons))

    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 18
        weights = [rng.randint(0, 9) for _ in range(n)]
        order = list(range(n))
        rng.shuffle(order)
        cons = []
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < 0.08:
                    cons.append((order[a], order[b]))
        target = list(order)
        out.append((weights, target, cons))
    return out
