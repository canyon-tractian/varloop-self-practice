SPEC = '''count_paths_with_same_min_max(n, adj): Given a directed acyclic graph on n nodes (indices 0 through n-1) and an integer weight on every edge, return the number of distinct paths from node 0 to node n-1 whose maximum edge weight equals its minimum edge weight.

adj is a list of length n. adj[i] is a list of (j, w) tuples describing edges i -> j with integer weight w. Every edge goes from a lower-numbered node to a higher-numbered node, and no pair (i, j) appears more than once. If n == 1, return 1 (the empty path). Otherwise a path has at least one edge, and it is counted exactly when all edge weights on it are equal. Distinct paths are counted separately when they have different node sequences.

Input size limits: 1 <= n <= 2000; the total number of edges m <= 5000; weights are integers from -10^9 to 10^9. A solution must handle the largest allowed cases in about a second.

Worked example: n = 3, adj = [[(1, 5), (2, 5)], [(2, 5)], []]. The paths from node 0 to node 2 are 0 -> 2 with weight 5, and 0 -> 1 -> 2 with weights 5 and 5. Both have maximum equal to minimum, so the return value is 2.'''

ENTRY = "count_paths_with_same_min_max"

def brute(n, adj):
    if n == 1:
        return 1
    count = 0

    def rec(u, weights):
        nonlocal count
        if u == n - 1:
            if all(w == weights[0] for w in weights):
                count += 1
            return
        for v, w in adj[u]:
            rec(v, weights + [w])

    rec(0, [])
    return count

def gen_small(rng):
    cases = [
        (1, [[]]),
        (2, [[(1, 0)], []]),
        (2, [[(1, 10**9)], []]),
        (2, [[(1, -10**9)], []]),
        (2, [[], []]),
        (3, [[(1, 5), (2, 5)], [(2, 5)], []]),
        (3, [[(1, 5), (2, 7)], [(2, 5)], []]),
        (3, [[(1, 5)], [(2, 5)], []]),
        (3, [[(1, 5)], [(2, 6)], []]),
        (3, [[(2, 5)], [], []]),
        (4, [[(1, 1), (3, 1)], [(2, 1)], [(3, 1)], []]),
        (4, [[(1, 1), (2, 2)], [(3, 1)], [(3, 2)], []]),
        (4, [[(1, 1), (2, 1)], [(3, 2)], [(3, 1)], []]),
        (4, [[(1, 1), (2, 1), (3, 1)], [(3, 1)], [(3, 1)], []]),
        (4, [[(1, 7), (2, 7)], [(3, 7)], [(3, 7)], []]),
        (4, [[(1, 1)], [], [], []]),
        (5, [[(1, 9), (4, 9)], [(2, 9)], [(3, 9)], [(4, 9)], []]),
        (5, [[(1, 9), (4, 8)], [(2, 9)], [(3, 9)], [(4, 9)], []]),
        (5, [[(1, 9), (2, 9)], [(3, 9)], [(3, 9)], [(4, 9)], []]),
        (5, [[(1, 4), (2, 4), (3, 4), (4, 4)], [], [], [], []]),
        (5, [[(1, 4), (2, 4)], [(3, 5)], [(4, 4)], []]),
        (5, [[(1, 4), (2, 4)], [(3, 4)], [(4, 5)], []]),
    ]
    for _ in range(30):
        n = rng.randint(1, 6)
        adj = [[] for _ in range(n)]
        possible = [(i, j) for i in range(n) for j in range(i + 1, n)]
        rng.shuffle(possible)
        m = rng.randint(0, min(len(possible), 6))
        for i, j in possible[:m]:
            w = rng.choice([0, 1, 2, -5, 10**9, -10**9])
            adj[i].append((j, w))
        cases.append((n, adj))
    return cases

def gen_large(rng):
    cases = []
    for variant in range(3):
        n = 2000
        layer_size = 20
        layers = n // layer_size
        adj = [[] for _ in range(n)]
        for layer in range(layers - 1):
            base = layer * layer_size
            nxt = (layer + 1) * layer_size
            for off in range(layer_size):
                u = base + off
                v1 = nxt + ((off + variant) % layer_size)
                v2 = nxt + ((off + 1 + variant) % layer_size)
                adj[u].append((v1, rng.randint(-10**9, 10**9)))
                adj[u].append((v2, rng.randint(-10**9, 10**9)))
        cases.append((n, adj))
    return cases
