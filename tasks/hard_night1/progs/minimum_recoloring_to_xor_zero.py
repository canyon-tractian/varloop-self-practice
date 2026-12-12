SPEC = '''
minimum_recoloring_to_xor_zero(n, edges, colors)

You are given a tree with n nodes numbered 0 through n - 1. Node 0 is the root.
`edges` is a list of [u, v] pairs describing the undirected tree edges.
`colors` has length n; colors[i] is 0 for blue and 1 for red.

A root-to-leaf path is a path from node 0 to a node with no children.
The path-xor of such a path is the xor of the colors of the nodes on the path,
including the root and the leaf.

You may recolor nodes, which flips 0 to 1 and 1 to 0. After recoloring, every
root-to-leaf path-xor must be 0. Return the minimum number of nodes that must
be recolored.

Input limits: 0 <= n <= 10000; edges defines a tree on n nodes; colors has
length n with entries 0 or 1. The solution must handle the largest sizes in
about one second.

Worked example:
minimum_recoloring_to_xor_zero(3, [[0, 1], [0, 2]], [1, 0, 1]) == 1
Recolor node 1 from blue to red; then both root-to-leaf path-xors are 0.
'''

ENTRY = "minimum_recoloring_to_xor_zero"


def brute(n, edges, colors):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    best = n + 1
    for mask in range(1 << n):
        final = [colors[i] ^ ((mask >> i) & 1) for i in range(n)]
        stack = [(0, -1, final[0])]
        ok = True
        while stack:
            u, parent, x = stack.pop()
            children = [w for w in adj[u] if w != parent]
            if not children:
                if x != 0:
                    ok = False
                    break
                continue
            for w in children:
                stack.append((w, u, x ^ final[w]))
        if ok:
            cost = bin(mask).count("1")
            if cost < best:
                best = cost
                if best == 0:
                    return 0
    return best


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [0]),
        (1, [], [1]),
        (2, [[0, 1]], [0, 0]),
        (2, [[0, 1]], [1, 0]),
        (2, [[0, 1]], [0, 1]),
        (2, [[0, 1]], [1, 1]),
        (3, [[0, 1], [0, 2]], [0, 0, 0]),
        (3, [[0, 1], [0, 2]], [1, 0, 1]),
        (3, [[0, 1], [1, 2]], [0, 0, 0]),
        (3, [[0, 1], [1, 2]], [1, 1, 1]),
        (4, [[0, 1], [1, 2], [1, 3]], [0, 0, 0, 0]),
        (4, [[0, 1], [1, 2], [1, 3]], [1, 1, 1, 1]),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 0, 0, 0]),
        (4, [[0, 1], [0, 2], [0, 3]], [0, 1, 1, 1]),
        (5, [[0, 1], [1, 2], [2, 3], [2, 4]], [0, 0, 0, 0, 0]),
        (5, [[0, 1], [1, 2], [2, 3], [2, 4]], [1, 0, 1, 0, 1]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [0, 0, 0, 0, 0, 0]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [1, 1, 1, 1, 1, 1]),
        (7, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6]], [1, 0, 0, 0, 0, 0, 0]),
        (7, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6]], [0, 1, 1, 1, 1, 1, 1]),
        (8, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]], [0, 0, 0, 0, 0, 0, 0, 0]),
        (8, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]], [1, 1, 1, 1, 1, 1, 1, 1]),
        (8, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]], [1, 0, 1, 0, 1, 0, 1, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(2, 8)
        edges = []
        for i in range(1, n):
            j = rng.randint(0, i - 1)
            edges.append([j, i])
        colors = [rng.randint(0, 1) for _ in range(n)]
        cases.append((n, edges, colors))
    return cases


def gen_large(rng):
    cases = []

    n = 10000
    edges = [[0, i] for i in range(1, n)]
    colors = [rng.randint(0, 1) for _ in range(n)]
    cases.append((n, edges, colors))

    n = 8000
    edges = []
    for i in range(1, n):
        j = rng.randint(0, i - 1)
        edges.append([j, i])
    colors = [rng.randint(0, 1) for _ in range(n)]
    cases.append((n, edges, colors))

    n = 5000
    edges = []
    for i in range(n):
        for child in (2 * i + 1, 2 * i + 2):
            if child < n:
                edges.append([i, child])
    colors = [rng.randint(0, 1) for _ in range(n)]
    cases.append((n, edges, colors))

    return cases
