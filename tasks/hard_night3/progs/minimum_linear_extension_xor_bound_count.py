import itertools
import random

SPEC = '''
minimum_linear_extension_xor_bound_count(n, constraints, labels, threshold)

You are given a finite poset on elements 0..n-1, represented by an acyclic list of
strict precedence constraints (a, b) meaning a must appear before b in every
linear extension. You are also given labels, a list of n nonnegative integers,
and an integer threshold.

For a linear extension p (a permutation of range(n)), form the position-label
xor sequence by taking the xor of labels of the first k elements of p for each
k = 1..n. The extension is valid iff every one of those prefix xors is strictly
below threshold. Return the number of valid linear extensions as an int.

Rules:
- n may be 0; the empty extension is valid and returns 1.
- labels has length n and each label is in {0, 1, 2, 3}.
- threshold is an integer in {0, 1, 2, 3}.
- constraints is acyclic and has length at most 60.
- The largest inputs have n = 18; a correct solution must handle all three
  largest test cases in about one second.
- Brute force is not expected to work for n = 18.

Worked example:
minimum_linear_extension_xor_bound_count(2, [], [1, 1], 2) == 2
Reason: both permutations have prefix xors 1 then 0, and both are below 2.
'''

ENTRY = "minimum_linear_extension_xor_bound_count"


def brute(n, constraints, labels, threshold):
    if n == 0:
        return 1
    count = 0
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for i, x in enumerate(perm):
            pos[x] = i
        ok = True
        for a, b in constraints:
            if not (pos[a] < pos[b]):
                ok = False
                break
        if not ok:
            continue
        x = 0
        for xel in perm:
            x ^= labels[xel]
            if not (x < threshold):
                ok = False
                break
        if ok:
            count += 1
    return count


def _random_dag(rng, n, density):
    constraints = []
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < density:
                constraints.append((i, j))
    return constraints


def gen_small(rng):
    cases = [
        (0, [], [], 0),
        (0, [], [], 3),
        (1, [], [0], 1),
        (1, [], [3], 3),
        (1, [], [3], 4),
        (2, [], [0, 0], 1),
        (2, [], [1, 1], 2),
        (2, [], [1, 1], 1),
        (2, [(0, 1)], [3, 3], 4),
        (2, [(0, 1)], [3, 3], 3),
        (2, [(0, 1)], [2, 2], 2),
        (3, [(0, 1), (1, 2)], [1, 2, 3], 4),
        (3, [(0, 1), (1, 2)], [1, 2, 3], 3),
        (3, [(0, 2)], [1, 1, 1], 2),
        (3, [(0, 1), (0, 2)], [2, 2, 2], 3),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 1, 1], 2),
        (4, [(0, 2), (1, 2), (2, 3)], [3, 3, 3, 3], 4),
        (4, [(0, 1), (2, 3)], [1, 2, 3, 0], 2),
        (4, [], [3, 2, 1, 0], 4),
        (4, [], [3, 2, 1, 0], 3),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 2, 3, 0, 2], 4),
        (5, [(0, 2), (1, 2), (2, 4)], [1, 1, 1, 1, 1], 2),
        (5, [], [3, 3, 3, 3, 3], 4),
        (5, [], [3, 3, 3, 3, 3], 3),
        (5, [(0, 4)], [2, 2, 2, 2, 2], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        constraints = _random_dag(rng, n, 0.35)
        labels = [rng.randint(0, 3) for _ in range(n)]
        threshold = rng.randint(0, 3)
        cases.append((n, constraints, labels, threshold))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 18
        constraints = _random_dag(rng, n, 0.12)
        labels = [rng.randint(0, 3) for _ in range(n)]
        threshold = rng.choice([1, 2, 3])
        cases.append((n, constraints, labels, threshold))
    return cases
