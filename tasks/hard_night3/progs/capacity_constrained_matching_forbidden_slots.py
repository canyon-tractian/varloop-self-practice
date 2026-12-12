import itertools

SPEC = '''
capacity_constrained_matching_forbidden_slots(left_capacities, right_capacities, edges, forbidden_labels)

Find a maximum matching in a bipartite slot graph under per-slot capacities and forbidden edge labels.

Arguments:
- left_capacities: list of n nonnegative integers. Left slot i may be used at most left_capacities[i] times.
- right_capacities: list of m nonnegative integers. Right slot j may be used at most right_capacities[j] times.
- edges: list of triples (i, j, label), where 0 <= i < n, 0 <= j < m, and label is an integer. Each edge may be used at most once.
- forbidden_labels: list of labels. An edge whose label is in forbidden_labels may not be used.

Return value:
- An integer: the maximum possible total number of used edges.

Rules:
- Every used edge must satisfy 0 <= i < n, 0 <= j < m, and label not in forbidden_labels.
- For every left slot i, the number of used edges incident to i is at most left_capacities[i].
- For every right slot j, the number of used edges incident to j is at most right_capacities[j].
- No edge is used more than once.

Input size limits:
- 0 <= n, m <= 150.
- 0 <= left_capacities[i], right_capacities[j] <= 3.
- 0 <= label <= 9.
- forbidden_labels contains labels from 0..9.
- edges contains at most 22500 unique triples.
- The largest inputs must be solved in about one second.

Worked example:
left_capacities = [1, 1]
right_capacities = [1, 1]
edges = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]
forbidden_labels = [1]
Return 2, using edges (0, 0, 0) and (1, 1, 0).
'''

ENTRY = "capacity_constrained_matching_forbidden_slots"

def brute(left_capacities, right_capacities, edges, forbidden_labels):
    allowed = [edge for edge in edges if edge[2] not in forbidden_labels]
    best = 0
    for size in range(len(allowed) + 1):
        found = False
        for combo in itertools.combinations(allowed, size):
            used_left = [0] * len(left_capacities)
            used_right = [0] * len(right_capacities)
            ok = True
            for i, j, _label in combo:
                used_left[i] += 1
                used_right[j] += 1
                if used_left[i] > left_capacities[i] or used_right[j] > right_capacities[j]:
                    ok = False
                    break
            if ok:
                best = size
                found = True
                break
        if found:
            break
    return best

def gen_small(rng):
    cases = [
        ([], [], [], []),
        ([0], [0], [], []),
        ([1], [1], [(0, 0, 0)], []),
        ([1], [1], [(0, 0, 0)], [0]),
        ([2], [1], [(0, 0, 0)], []),
        ([1, 1], [1, 1], [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)], [1]),
        ([1, 1], [1, 1], [(0, 0, 0), (1, 1, 0), (0, 1, 0), (1, 0, 0)], []),
        ([3], [0], [(0, 0, 2)], []),
        ([0, 1], [1, 0], [(0, 0, 1), (1, 0, 1)], [1]),
        ([1, 0], [0, 1], [(0, 1, 3)], [3]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        left_capacities = [rng.randint(0, 2) for _ in range(n)]
        right_capacities = [rng.randint(0, 2) for _ in range(m)]
        edges = []
        for i in range(n):
            for j in range(m):
                if rng.random() < 0.6:
                    edges.append((i, j, rng.randint(0, 2)))
        forbidden_labels = [label for label in range(3) if rng.random() < 0.3]
        cases.append((left_capacities, right_capacities, edges, forbidden_labels))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        m = 150
        left_capacities = [rng.randint(1, 3) for _ in range(n)]
        right_capacities = [rng.randint(1, 3) for _ in range(m)]
        edges = []
        for i in range(n):
            for j in range(m):
                edges.append((i, j, rng.randint(0, 4)))
        forbidden_labels = list(dict.fromkeys(rng.randint(0, 4) for _ in range(2)))
        cases.append((left_capacities, right_capacities, edges, forbidden_labels))
    return cases
