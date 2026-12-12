import itertools

SPEC = '''
degree_split_min_cover(left_budgets, right_budgets, edges)

You are given a bipartite graph with left vertices 0..len(left_budgets)-1 and right vertices 0..len(right_budgets)-1. Each vertex has a budget list: the set of possible selected degrees for that vertex.

Input rules:
- left_budgets and right_budgets are lists of nonempty lists of distinct nonnegative integers, each list sorted ascending.
- Every budget value is at most 3.
- edges is a list of [i, j] pairs, with 0 <= i < len(left_budgets), 0 <= j < len(right_budgets), and no duplicate pair appears.
- A valid selection is a subset of edges such that every vertex is incident to at least one selected edge and each vertex's selected degree is present in its corresponding budget list.
- Return the minimum number of edges in a valid selection. If no valid selection exists, return -1.

Limits:
- len(left_budgets) <= 60 and len(right_budgets) <= 60.
- len(edges) <= 1000.
- The solution must handle the largest inputs in about one second.

Worked example:
left_budgets = [[1, 2], [1]]
right_budgets = [[1], [1]]
edges = [[0, 0], [0, 1], [1, 0]]
Return 2, by selecting [0, 1] and [1, 0].
'''

ENTRY = "degree_split_min_cover"


def brute(left_budgets, right_budgets, edges):
    n = len(left_budgets)
    m = len(right_budgets)
    for size in range(0, len(edges) + 1):
        for combo in itertools.combinations(range(len(edges)), size):
            deg_l = [0] * n
            deg_r = [0] * m
            for idx in combo:
                i, j = edges[idx]
                deg_l[i] += 1
                deg_r[j] += 1
            ok = True
            for i in range(n):
                if deg_l[i] == 0 or deg_l[i] not in left_budgets[i]:
                    ok = False
                    break
            if ok:
                for j in range(m):
                    if deg_r[j] == 0 or deg_r[j] not in right_budgets[j]:
                        ok = False
                        break
            if ok:
                return size
    return -1


def gen_small(rng):
    cases = [
        ([], [], []),
        ([[1]], [], []),
        ([], [1], []),
        ([[1]], [1], []),
        ([[1]], [1], [[0, 0]]),
        ([[2]], [1], [[0, 0]]),
        ([[1, 2]], [1], [[0, 0]]),
        ([[1]], [[1, 2]], [[0, 0]]),
        ([[1], [1]], [[1], [1]], [[0, 0], [1, 1]]),
        ([[1], [1]], [[1], [1]], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([[1], [1]], [[1], [1]], [[0, 0], [0, 1]]),
        ([[1], [1]], [[1], [1]], [[0, 0], [1, 1], [0, 1]]),
        ([[1], [1]], [[1], [1]], [[0, 0], [1, 0]]),
        ([[1], [1]], [[1], [1]], [[0, 0], [1, 1], [0, 1], [1, 0]]),
        ([[1, 2], [1]], [[1], [1]], [[0, 0], [0, 1], [1, 0]]),
        ([[1, 2], [1, 2]], [[1, 2], [1, 2]], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([[2], [2]], [[2], [2]], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([[1], [2]], [[1], [2]], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([[1], [1], [1]], [[1], [1], [1]], [[0, 0], [1, 1], [2, 2]]),
        ([[1], [1], [1]], [[1], [1], [1]], [[0, 0], [1, 1], [2, 0]]),
        ([[1], [1], [1]], [[1], [1], [1]], [[0, 0], [1, 1], [2, 1]]),
        ([[1], [1], [1]], [[1], [1], [1]], [[0, 0], [1, 1], [2, 2], [0, 1]]),
        ([[1, 2], [1], [1]], [[1], [1], [1]], [[0, 0], [0, 1], [1, 1], [2, 2]]),
        ([[1], [1], [1]], [[1, 2], [1], [1]], [[0, 0], [1, 0], [2, 2]]),
        ([[1], [1], [1]], [[1], [1], [1]], [[0, 0], [1, 1], [2, 2], [0, 1], [1, 2], [2, 0]]),
    ]
    for _ in range(20):
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        edges = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.35:
                    edges.append([i, j])
        left_budgets = []
        right_budgets = []
        for _ in range(n):
            k = rng.randint(1, 2)
            left_budgets.append(sorted(rng.sample([1, 2], k)))
        for _ in range(m):
            k = rng.randint(1, 2)
            right_budgets.append(sorted(rng.sample([1, 2], k)))
        cases.append((left_budgets, right_budgets, edges))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60
        m = 60
        edges = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.25:
                    edges.append([i, j])
        left_budgets = [[1] for _ in range(n)]
        right_budgets = [[1] for _ in range(m)]
        cases.append((left_budgets, right_budgets, edges))
    return cases
