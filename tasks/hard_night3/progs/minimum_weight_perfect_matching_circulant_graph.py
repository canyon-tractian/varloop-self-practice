import itertools
import random

SPEC = '''
minimum_weight_perfect_matching_circulant_graph(n, connection_set, threshold, forbidden, left_caps, right_caps)

Find a minimum-weight perfect matching in a circulant bipartite graph.

Left vertices are 0..n-1 and right vertices are 0..n-1. An edge from left i to right j exists iff residue = (j - i) % n is in connection_set. The edge weight is 1 if residue <= threshold else 2. Edges listed in forbidden are not allowed. left_caps[i] and right_caps[j] are integers >= 1 and are upper bounds on the number of matching edges incident to vertex i or j; a perfect matching uses exactly one edge per vertex.

Return a tuple (total_weight, matching), where matching is a list of [i, j] pairs sorted by i. Return None if no perfect matching exists.

Input limits: 0 <= n <= 150; connection_set contains distinct residues in [0, n-1] and has size at most 5; 0 <= threshold <= n-1; forbidden contains distinct [i, j] pairs; caps are integers >= 1. The largest instances have n = 150, connection_set size at most 3, at most 30 forbidden edges, and all caps equal to 1; a correct solution must handle all three largest instances in about a second.

Worked example:
minimum_weight_perfect_matching_circulant_graph(3, [0, 1], 0, [], [1, 1, 1], [1, 1, 1])
returns (3, [[0, 0], [1, 1], [2, 2]])
'''

ENTRY = "minimum_weight_perfect_matching_circulant_graph"


def brute(n, connection_set, threshold, forbidden, left_caps, right_caps):
    if any(c < 1 for c in left_caps) or any(c < 1 for c in right_caps):
        return None
    allowed = set(connection_set)
    forbidden_set = {(int(i), int(j)) for i, j in forbidden}

    def weight(residue):
        return 1 if residue <= threshold else 2

    best = None
    best_matching = None
    for perm in itertools.permutations(range(n)):
        total = 0
        matching = []
        ok = True
        for i, j in enumerate(perm):
            residue = (j - i) % n
            if residue not in allowed:
                ok = False
                break
            if (i, j) in forbidden_set:
                ok = False
                break
            total += weight(residue)
            matching.append([i, j])
        if ok and (best is None or total < best):
            best = total
            best_matching = matching
    if best is None:
        return None
    return (best, best_matching)


def gen_small(rng):
    edge_cases = [
        (0, [], 0, [], [], []),
        (1, [0], 0, [], [1], [1]),
        (2, [0, 1], 0, [], [1, 1], [1, 1]),
        (2, [0, 1], 1, [], [1, 1], [1, 1]),
        (3, [0, 1, 2], 2, [], [1, 1, 1], [1, 1, 1]),
        (3, [0, 1, 2], 0, [], [1, 1, 1], [1, 1, 1]),
        (3, [0, 1], 0, [[0, 1]], [1, 1, 1], [1, 1, 1]),
        (4, [0, 1, 2, 3], 0, [], [1, 1, 1, 1], [1, 1, 1, 1]),
        (5, [0, 1, 2, 3, 4], 4, [], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]),
        (5, [0], 0, [], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]),
        (5, [0, 4], 0, [[0, 4]], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]),
    ]
    tuples = list(edge_cases)
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        if n == 0:
            connection = []
            threshold = 0
            forbidden = []
            left_caps = []
            right_caps = []
        else:
            connection = [r for r in range(n) if rng.random() < 0.5]
            if not connection:
                connection = [0]
            threshold = rng.randint(0, n - 1)
            forbidden = []
            for _ in range(rng.randint(0, 3)):
                i = rng.randint(0, n - 1)
                j = rng.randint(0, n - 1)
                if [i, j] not in forbidden:
                    forbidden.append([i, j])
            left_caps = [rng.randint(1, 2) for _ in range(n)]
            right_caps = [rng.randint(1, 2) for _ in range(n)]
        tuples.append((n, connection, threshold, forbidden, left_caps, right_caps))
    return tuples


def gen_large(rng):
    n = 150
    forb2 = [[i, (i + 3) % n] for i in range(10)]
    forb3 = [[i, (i + 1) % n] for i in range(20)]
    return [
        (n, [0, 1, 2], 1, [], [1] * n, [1] * n),
        (n, [0, 2, 5], 2, forb2, [1] * n, [1] * n),
        (n, [0, 1], 0, forb3, [1] * n, [1] * n),
    ]
