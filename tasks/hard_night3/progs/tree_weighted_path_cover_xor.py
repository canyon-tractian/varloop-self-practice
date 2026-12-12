SPEC = '''
tree_weighted_path_cover_xor(n, edges, node_labels, edge_weights, required)

The graph is a weighted path on nodes 0..n-1 with edges (i, i+1) for i in 0..n-2.
edges is a list of [u, v] pairs matching those edges. node_labels is a list of n bits.
edge_weights is a list of n-1 positive integers. required is a list of node indices.

A chosen path is a subpath [l, r], 0 <= l <= r < n. Its weight is the sum of
edge_weights[l:r] (empty sum for l == r, so a single node has weight 0).
Its parity is the xor of node_labels[l..r]; it must be 0.

Choose any number of such even-parity subpaths, possibly overlapping, so that every
node in required is covered by at least one chosen subpath. Minimize the sum of the
chosen subpaths' weights. Return that minimum as an int, or -1 if no such choice exists.
If required is empty, return 0.

Limits: n up to 2000, required up to n nodes, labels are 0/1, edge weights are positive
integers up to 10^9. A solution must handle the largest inputs in about one second.

Worked example:
n = 5
edges = [[0,1],[1,2],[2,3],[3,4]]
node_labels = [1,0,1,0,1]
edge_weights = [1,2,1,3]
required = [0,2,4]
The minimum is 7: choose subpath [0,2] with weight 1+2=3 and subpath [2,4] with
weight 1+3=4.
'''

ENTRY = "tree_weighted_path_cover_xor"


def brute(n, edges, node_labels, edge_weights, required):
    req = set(required)
    if not req:
        return 0

    candidates = []
    for l in range(n):
        xor = 0
        weight = 0
        for r in range(l, n):
            xor ^= node_labels[r]
            if r > l:
                weight += edge_weights[r - 1]
            if xor == 0:
                covered = set(range(l, r + 1))
                if covered & req:
                    candidates.append((l, r, weight, covered))

    best = None
    max_size = len(req)
    for size in range(1, max_size + 1):
        for idxs in itertools.combinations(range(len(candidates)), size):
            covered = set()
            total = 0
            for idx in idxs:
                _, _, weight, path_covered = candidates[idx]
                covered |= path_covered
                total += weight
            if req <= covered:
                if best is None or total < best:
                    best = total
    if best is None:
        return -1
    return best


def gen_small(rng):
    tuples = [
        (1, [], [0], [], [0]),
        (1, [], [1], [], [0]),
        (2, [[0, 1]], [1, 1], [5], [0, 1]),
        (2, [[0, 1]], [1, 0], [5], [0, 1]),
        (2, [[0, 1]], [0, 1], [5], [0, 1]),
        (3, [[0, 1], [1, 2]], [1, 1, 1], [1, 1], [0, 2]),
        (3, [[0, 1], [1, 2]], [1, 0, 1], [1, 1], [0, 2]),
        (4, [[0, 1], [1, 2], [2, 3]], [0, 1, 1, 0], [1, 1, 1], [1, 2]),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 0, 0, 1], [1, 1, 1], [0, 3]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [1, 0, 1, 0, 1], [1, 2, 1, 3], [0, 2, 4]),
        (3, [[0, 1], [1, 2]], [1, 0, 1], [1, 1], []),
        (4, [[0, 1], [1, 2], [2, 3]], [1, 0, 0, 1], [1, 1, 1], [0]),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 6)
        labels = [rng.randint(0, 1) for _ in range(n)]
        weights = [rng.randint(1, 5) for _ in range(n - 1)]
        edges = [[i, i + 1] for i in range(n - 1)]
        if rng.random() < 0.15:
            req = []
        else:
            k = rng.randint(1, min(3, n))
            req = sorted(rng.sample(range(n), k))
        tuples.append((n, edges, labels, weights, req))
    return tuples


def gen_large(rng):
    tuples = []
    for mode in range(3):
        n = 2000
        labels = [rng.randint(0, 1) for _ in range(n)]
        weights = [rng.randint(1, 10) for _ in range(n - 1)]
        edges = [[i, i + 1] for i in range(n - 1)]
        if mode == 0:
            req = list(range(n))
        elif mode == 1:
            req = list(range(0, n, 10))
        else:
            req = list(range(0, n, 2))
        tuples.append((n, edges, labels, weights, req))
    return tuples
