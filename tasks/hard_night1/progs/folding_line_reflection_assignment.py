import itertools

SPEC = '''
folding_line_reflection_assignment(points, anchors, weights, allowed)

You are given n points on a line, n reflection lines on the same line, and n nonnegative integer weights. A reflection across the line at anchor a maps a point x to x' = 2*a - x. For a point p and anchor a, the transformed distance is |p - x'| = 2*abs(p - a).

Choose a permutation pi of anchor indices to points such that every pair (i, pi(i)) is allowed. For each i define cost_i = 2*abs(points[i] - anchors[pi(i)]) + weights[i]. The objective is max_i cost_i. Return the minimum possible objective over all compatible permutations. If no compatible permutation exists, return None. For n = 0, return 0.

Input limits: 0 <= n <= 120. points and anchors are integers in [-1000000000, 1000000000]. weights are integers in [0, 1000000000]. allowed is a list of unique [i, j] pairs with 0 <= i, j < n. The solution must handle the largest sizes in about a second.

Worked example:
folding_line_reflection_assignment([1, 4], [2, 5], [1, 2], [[0, 0], [0, 1], [1, 0], [1, 1]]) == 4
'''

ENTRY = "folding_line_reflection_assignment"


def brute(points, anchors, weights, allowed):
    n = len(points)
    if n == 0:
        return 0
    allowed_set = set((int(pair[0]), int(pair[1])) for pair in allowed)
    best = None
    for perm in itertools.permutations(range(n)):
        ok = True
        costs = []
        for i in range(n):
            j = perm[i]
            if (i, j) not in allowed_set:
                ok = False
                break
            costs.append(2 * abs(points[i] - anchors[j]) + weights[i])
        if not ok:
            continue
        value = max(costs)
        if best is None or value < best:
            best = value
    return best


def gen_small(rng):
    tuples = [
        ([], [], [], []),
        ([5], [7], [3], [[0, 0]]),
        ([5], [7], [3], []),
        ([1, 2], [3, 4], [0, 0], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([0, 0], [0, 0], [0, 0], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([-1000000000], [1000000000], [1000000000], [[0, 0]]),
        ([0, 1], [0, 1], [0, 0], [[0, 0]]),
        ([2, 2], [2, 2], [5, 5], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([3, 3], [4, 4], [0, 0], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([-5, 10], [10, -5], [7, 8], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([1, 2, 3], [3, 2, 1], [0, 0, 0], [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]),
        ([1, 2, 3], [3, 2, 1], [0, 0, 0], [[0, 0], [1, 1], [2, 2]]),
        ([0, 0, 0], [0, 0, 0], [9, 9, 9], [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]),
        ([0, 0], [0, 1], [0, 0], [[0, 0], [1, 0]]),
        ([4, 1], [1, 4], [2, 3], [[0, 0], [1, 1]]),
    ]
    while len(tuples) < 27:
        n = rng.randint(0, 5)
        points = [rng.randint(-20, 20) for _ in range(n)]
        anchors = [rng.randint(-20, 20) for _ in range(n)]
        weights = [rng.randint(0, 10) for _ in range(n)]
        allowed = []
        for i in range(n):
            for j in range(n):
                if rng.random() < 0.6:
                    allowed.append([i, j])
        tuples.append((points, anchors, weights, allowed))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 120
        points = [rng.randint(-1000, 1000) for _ in range(n)]
        anchors = [rng.randint(-1000, 1000) for _ in range(n)]
        weights = [rng.randint(0, 20) for _ in range(n)]
        allowed = [[i, j] for i in range(n) for j in range(n)]
        tuples.append((points, anchors, weights, allowed))
    return tuples
