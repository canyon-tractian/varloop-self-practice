SPEC = '''
minimum_adjacent_xor_permutation(weights, edges)

You are given n weighted items with nonnegative integer weights weights[0..n-1] and a directed acyclic feasibility graph edges, where each edge [i, j] means item i must appear before item j in the permutation.

Return a tuple (minimum_xor, permutation):
- permutation is a list of indices 0..n-1, a permutation of all items, satisfying every edge constraint: if [i, j] is an edge, position(i) < position(j).
- minimum_xor is the xor of the products of adjacent weights in that permutation: xor_{k=0}^{n-2} weights[permutation[k]] * weights[permutation[k+1]]. For n <= 1 this xor is 0.
- Among all feasible permutations choose one with minimal minimum_xor. If several achieve the minimum, return the lexicographically smallest permutation, comparing lists element by element.

Input limits: 0 <= n <= 14; weights are nonnegative integers up to 10^9; edges is a list of [i, j] with 0 <= i, j < n and the graph is acyclic. The largest inputs must be solved in about one second.

Worked example:
minimum_adjacent_xor_permutation([1, 2, 3], [])
returns (1, [2, 1, 3]).
'''

ENTRY = "minimum_adjacent_xor_permutation"

def brute(weights, edges):
    n = len(weights)
    edge_list = [tuple(edge) for edge in edges]
    best_xor = None
    best_perm = None
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for index, node in enumerate(perm):
            pos[node] = index
        feasible = True
        for i, j in edge_list:
            if pos[i] >= pos[j]:
                feasible = False
                break
        if not feasible:
            continue
        current_xor = 0
        for k in range(n - 1):
            current_xor ^= weights[perm[k]] * weights[perm[k + 1]]
        perm_list = list(perm)
        if (
            best_xor is None
            or current_xor < best_xor
            or (current_xor == best_xor and perm_list < best_perm)
        ):
            best_xor = current_xor
            best_perm = perm_list
    if best_xor is None:
        return (0, [])
    return (best_xor, best_perm)

def gen_small(rng):
    cases = [
        ([], []),
        ([0], []),
        ([5], []),
        ([7, 7], []),
        ([1, 2], []),
        ([1, 2, 3], []),
        ([1, 2, 3], [[0, 1]]),
        ([1, 2, 3], [[0, 2], [1, 2]]),
        ([1, 2, 3, 4], [[0, 1], [1, 2], [2, 3]]),
        ([1, 2, 3, 4], [[0, 2], [1, 2], [2, 3]]),
        ([3, 1, 2], [[0, 1], [1, 2]]),
        ([9, 8, 7, 6, 5], [[0, 4], [1, 3], [2, 4]]),
    ]
    for _ in range(18):
        n = rng.randint(0, 5)
        weights = [rng.randint(0, 9) for _ in range(n)]
        order = list(range(n))
        rng.shuffle(order)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.35:
                    edges.append([order[i], order[j]])
        cases.append((weights, edges))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 14
        weights = [rng.randint(0, 1000) for _ in range(n)]
        order = list(range(n))
        rng.shuffle(order)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.18:
                    edges.append([order[i], order[j]])
        cases.append((weights, edges))
    return cases
