import random
import itertools

SPEC = '''
minimum_bottleneck_tree_count_in_complete_dag(n, weights, threshold=None)

Given a weighted complete DAG on vertices 0, 1, ..., n-1, there is exactly one arc i -> j for every i < j. weights is a list of n lists of length n; weights[i][j] is the weight of arc i -> j for i < j and 0 otherwise.

A spanning out-arborescence rooted at 0 is obtained by choosing, for every vertex j >= 1, exactly one parent p(j) with 0 <= p(j) < j. The arcs (p(j), j) then form a spanning tree rooted at 0. The bottleneck of such an arborescence is max_{j >= 1} weights[p(j)][j].

If threshold is None, return the minimum bottleneck value over all spanning out-arborescences. If n == 0, return None. If n == 1, return 0. If threshold is not None, return the number of spanning out-arborescences whose bottleneck is at most threshold. For n == 0, return 1. For n == 1, return 1 if threshold >= 0 else 0.

Input limits: 0 <= n <= 17; weights[i][j] are nonnegative integers at most 10^9; threshold is None or a nonnegative integer at most 10^9. The solution must handle the largest sizes in about a second.

Worked example: n = 3 and weights = [[0, 5, 1], [0, 0, 2], [0, 0, 0]]. Vertex 1 must have parent 0. Vertex 2 may have parent 0 or 1. Both choices have bottleneck 5. Therefore threshold=5 returns 2, threshold=4 returns 0, and threshold=None returns 5.
'''

ENTRY = "minimum_bottleneck_tree_count_in_complete_dag"

def brute(n, weights, threshold=None):
    if n == 0:
        return None if threshold is None else 1
    if n == 1:
        if threshold is None:
            return 0
        return 1 if threshold >= 0 else 0

    best = None
    count = 0
    for choice in itertools.product(*[range(j) for j in range(1, n)]):
        bottleneck = 0
        for j in range(1, n):
            p = choice[j - 1]
            w = weights[p][j]
            if w > bottleneck:
                bottleneck = w
        if threshold is None:
            if best is None or bottleneck < best:
                best = bottleneck
        else:
            if bottleneck <= threshold:
                count += 1
    if threshold is None:
        return best
    return count

def gen_small(rng):
    cases = []
    cases.append((0, [], None))
    cases.append((0, [], 5))

    cases.append((1, [[0]], None))
    cases.append((1, [[0]], 0))
    cases.append((1, [[0]], 10))

    cases.append((2, [[0, 7], [0, 0]], None))
    cases.append((2, [[0, 7], [0, 0]], 7))
    cases.append((2, [[0, 7], [0, 0]], 6))

    cases.append((3, [[0, 4, 4], [0, 0, 4], [0, 0, 0]], 4))
    cases.append((3, [[0, 4, 4], [0, 0, 4], [0, 0, 0]], 3))
    cases.append((3, [[0, 4, 4], [0, 0, 4], [0, 0, 0]], None))

    cases.append((3, [[0, 0, 100], [0, 0, 0], [0, 0, 0]], 100))
    cases.append((3, [[0, 0, 100], [0, 0, 0], [0, 0, 0]], 99))
    cases.append((3, [[0, 100, 0], [0, 0, 100], [0, 0, 0]], None))

    cases.append((4, [[0, 1, 9, 2], [0, 0, 3, 8], [0, 0, 0, 4], [0, 0, 0, 0]], 4))
    cases.append((4, [[0, 1, 9, 2], [0, 0, 3, 8], [0, 0, 0, 4], [0, 0, 0, 0]], None))
    cases.append((4, [[0, 5, 5, 5], [0, 0, 5, 5], [0, 0, 0, 5], [0, 0, 0, 0]], 5))
    cases.append((4, [[0, 5, 5, 5], [0, 0, 5, 5], [0, 0, 0, 5], [0, 0, 0, 0]], 4))

    for _ in range(15):
        n = rng.randint(1, 5)
        weights = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                weights[i][j] = rng.randint(0, 6)
        threshold = rng.choice([None, 0, 2, 6])
        cases.append((n, weights, threshold))

    return cases

def gen_large(rng):
    cases = []
    for idx in range(3):
        n = 17
        weights = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                weights[i][j] = rng.randint(0, 9)
        if idx == 0:
            threshold = None
        elif idx == 1:
            threshold = rng.randint(0, 9)
        else:
            threshold = 10
        cases.append((n, weights, threshold))
    return cases
