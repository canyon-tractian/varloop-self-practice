import itertools

SPEC = '''
linear_arrangement_dag_feedback_min_swaps(n, edges, current)

You are given a directed acyclic graph (DAG) on nodes 0..n-1 and a current linear arrangement `current` of those nodes.

Rules:
- `edges` is a list of [u, v] meaning u must appear before v in the final arrangement.
- `current` is a permutation of 0..n-1.
- A final arrangement is valid iff it is a linear extension of the DAG: for every edge [u, v], u appears before v.
- You may perform adjacent swaps: choose two neighboring positions in the current arrangement and exchange the two nodes there.
- Return the minimum number of adjacent swaps needed to transform `current` into any valid arrangement.

Input size limits:
- 0 <= n <= 18.
- edges contains no duplicate edges and no self-loops; the graph is acyclic.
- current is a permutation of 0..n-1.
- The solution must handle n = 18 in about a second.

Worked example:
linear_arrangement_dag_feedback_min_swaps(3, [[0, 1], [1, 2]], [2, 1, 0])
returns 3, because the only valid arrangement is [0, 1, 2], and reversing three elements takes three adjacent swaps.
'''

ENTRY = "linear_arrangement_dag_feedback_min_swaps"

def brute(n, edges, current):
    nodes = list(range(n))
    best = None
    for perm in itertools.permutations(nodes):
        pos = [0] * n
        for i, v in enumerate(perm):
            pos[v] = i
        valid = True
        for u, v in edges:
            if pos[u] >= pos[v]:
                valid = False
                break
        if not valid:
            continue
        rank = [pos[v] for v in current]
        cost = 0
        for i in range(n):
            for j in range(i + 1, n):
                if rank[i] > rank[j]:
                    cost += 1
        if best is None or cost < best:
            best = cost
    if best is None:
        return 0
    return best

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [0]),
        (2, [], [0, 1]),
        (2, [], [1, 0]),
        (2, [[0, 1]], [0, 1]),
        (2, [[0, 1]], [1, 0]),
        (3, [], [2, 0, 1]),
        (3, [[0, 1]], [1, 0, 2]),
        (3, [[0, 1], [1, 2]], [0, 1, 2]),
        (3, [[0, 1], [1, 2]], [2, 1, 0]),
        (3, [[0, 1], [1, 2]], [1, 2, 0]),
        (3, [[0, 1], [0, 2]], [1, 2, 0]),
        (3, [[0, 1], [0, 2]], [2, 1, 0]),
        (4, [[0, 1], [1, 2], [2, 3]], [3, 2, 1, 0]),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [3, 2, 1, 0]),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [0, 1, 2, 3]),
        (4, [[0, 2], [1, 2]], [2, 1, 0, 3]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [4, 3, 2, 1, 0]),
        (5, [[0, 2], [1, 2], [2, 4]], [4, 3, 2, 1, 0]),
        (5, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4]], [4, 3, 2, 1, 0]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [5, 4, 3, 2, 1, 0]),
        (6, [[0, 2], [1, 2], [2, 4], [3, 4]], [5, 4, 3, 2, 1, 0]),
        (6, [[0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [3, 5]], [5, 4, 3, 2, 1, 0]),
        (6, [[0, 3], [1, 3], [2, 3], [3, 4], [3, 5]], [5, 4, 3, 2, 1, 0]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [0, 5]], [5, 4, 3, 2, 1, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        order = list(range(n))
        rng.shuffle(order)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append([order[i], order[j]])
        cur = list(range(n))
        rng.shuffle(cur)
        cases.append((n, edges, cur))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 18
        order = list(range(n))
        rng.shuffle(order)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.08:
                    edges.append([order[i], order[j]])
        cur = list(range(n))
        rng.shuffle(cur)
        cases.append((n, edges, cur))
    return cases
