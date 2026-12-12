import random
import itertools

SPEC = '''
subtree_xor_parking_assignment(n, parent, labels, k)

You are given a rooted tree with n vertices, root 0, and one unit capacity per vertex.
parent[0] is -1; for i > 0, parent[i] is the parent of i. labels[i] is an integer in [0, 255].
Choose a rooted connected subtree containing the root, with at most k vertices, maximizing the number
of chosen vertices whose label is even (labels[i] % 2 == 0). A vertex may be chosen only if all of its
ancestors up to the root are also chosen.

Return the maximum possible number of even-labeled chosen vertices as an integer.

Limits: 0 <= n <= 2000, 0 <= k <= 64, labels[i] in [0, 255]. The solution must handle the largest
inputs in about one second.

Worked example:
n = 4
parent = [-1, 0, 0, 1]
labels = [1, 0, 1, 0]
k = 3
The best choice is vertices {0, 1, 3}: labels 1, 0, 0, giving 2 even labels.
Return 2.
'''

ENTRY = "subtree_xor_parking_assignment"


def brute(n, parent, labels, k):
    if n == 0 or k < 1:
        return 0
    best = 0
    for size in range(1, min(k, n) + 1):
        for combo in itertools.combinations(range(n), size):
            chosen = set(combo)
            if 0 not in chosen:
                continue
            ok = True
            for i in chosen:
                if i == 0:
                    continue
                if parent[i] not in chosen:
                    ok = False
                    break
            if not ok:
                continue
            count = sum(1 for i in chosen if labels[i] % 2 == 0)
            if count > best:
                best = count
    return best


def _random_tree(rng, n):
    parent = [-1] * n
    for i in range(1, n):
        parent[i] = rng.randrange(i)
    labels = [rng.randrange(4) for _ in range(n)]
    return parent, labels


def gen_small(rng):
    tuples = [
        (0, [], [], 0),
        (1, [-1], [0], 1),
        (1, [-1], [1], 1),
        (1, [-1], [0], 0),
        (2, [-1, 0], [0, 0], 1),
        (2, [-1, 0], [1, 0], 2),
        (2, [-1, 0], [1, 1], 2),
        (3, [-1, 0, 0], [0, 1, 1], 2),
        (3, [-1, 0, 0], [1, 0, 0], 3),
        (4, [-1, 0, 0, 1], [1, 0, 1, 0], 3),
        (4, [-1, 0, 0, 1], [1, 1, 1, 1], 4),
        (5, [-1, 0, 1, 1, 2], [0, 0, 0, 1, 1], 4),
        (5, [-1, 0, 1, 1, 2], [1, 1, 1, 1, 1], 5),
        (6, [-1, 0, 1, 2, 2, 3], [0, 1, 0, 1, 0, 1], 6),
        (6, [-1, 0, 1, 2, 2, 3], [1, 1, 1, 1, 1, 1], 6),
        (7, [-1, 0, 0, 0, 1, 1, 4], [0, 1, 0, 1, 0, 1, 0], 7),
        (7, [-1, 0, 0, 0, 1, 1, 4], [1, 1, 1, 1, 1, 1, 1], 7),
        (8, [-1, 0, 1, 2, 3, 4, 5, 6], [0, 0, 0, 0, 0, 0, 0, 0], 8),
        (8, [-1, 0, 1, 2, 3, 4, 5, 6], [1, 1, 1, 1, 1, 1, 1, 1], 8),
        (8, [-1, 0, 1, 2, 3, 4, 5, 6], [0, 1, 0, 1, 0, 1, 0, 1], 5),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 7)
        parent, labels = _random_tree(rng, n)
        k = rng.randint(0, n)
        tuples.append((n, parent, labels, k))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        labels = [rng.randrange(256) for _ in range(n)]
        k = 64
        tuples.append((n, parent, labels, k))
    return tuples
