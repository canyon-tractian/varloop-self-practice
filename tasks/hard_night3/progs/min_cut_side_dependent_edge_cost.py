SPEC = '''
min_cut_side_dependent_edge_cost(n, s, t, edges)

You are given a directed graph with vertices 0 .. n-1, source s, sink t, and a list of directed edges.
Each edge is a tuple (u, v, c00, c01, c10, c11).

Label vertices by side of the cut: label 1 means the source side, label 0 means the sink side.
Vertex s is forced to label 1 and vertex t is forced to label 0.
For edge (u, v), the cost is c_ab when u has label a and v has label b.

The edge costs are nonnegative integers and are guaranteed to be submodular in the binary labels:
c00 + c11 <= c01 + c10 for every edge.

Return the minimum possible total edge cost over all choices of labels for the remaining vertices.

Input limits:
- 2 <= n <= 2500
- 0 <= len(edges) <= 30000
- 0 <= c00, c01, c10, c11 <= 1000000000
- s != t
- The solution must handle the largest inputs in about one second.

Worked example:
min_cut_side_dependent_edge_cost(3, 0, 2, [(0, 1, 0, 0, 4, 0), (1, 2, 0, 0, 3, 0)])
returns 3.
'''

ENTRY = "min_cut_side_dependent_edge_cost"

def brute(n, s, t, edges):
    if n < 2:
        return 0
    free = [v for v in range(n) if v != s and v != t]
    best = None
    for bits in itertools.product([0, 1], repeat=len(free)):
        x = [0] * n
        x[s] = 1
        x[t] = 0
        for v, b in zip(free, bits):
            x[v] = b
        total = 0
        for u, v, c00, c01, c10, c11 in edges:
            a = x[u]
            b = x[v]
            if a == 0 and b == 0:
                total += c00
            elif a == 0 and b == 1:
                total += c01
            elif a == 1 and b == 0:
                total += c10
            else:
                total += c11
        if best is None or total < best:
            best = total
    return best

def gen_small(rng):
    tuples = [
        (2, 0, 1, []),
        (2, 0, 1, [(0, 1, 0, 0, 5, 0)]),
        (2, 0, 1, [(0, 1, 0, 7, 0, 0)]),
        (3, 0, 2, []),
        (3, 0, 2, [(0, 2, 0, 0, 3, 0)]),
        (3, 0, 2, [(0, 1, 1, 1, 1, 1)]),
        (3, 0, 2, [(0, 1, 0, 0, 4, 0), (1, 2, 0, 0, 3, 0)]),
        (3, 0, 2, [(0, 1, 0, 0, 2, 0), (1, 2, 0, 0, 2, 0)]),
        (2, 0, 1, [(0, 1, 10**9, 10**9, 10**9, 10**9)]),
        (5, 0, 4, [(0, 4, 0, 0, 0, 0)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(2, 6)
        s = 0
        t = n - 1
        m = rng.randint(0, 8)
        edges = []
        for _ in range(m):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            c00 = rng.randint(0, 4)
            c11 = rng.randint(0, 4)
            need = c00 + c11
            c01 = rng.randint(0, 6)
            c10 = rng.randint(0, 6)
            while c01 + c10 < need:
                c10 += need - (c01 + c10)
            edges.append((u, v, c00, c01, c10, c11))
        tuples.append((n, s, t, edges))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2500
        s = 0
        t = n - 1
        m = 30000
        edges = []
        for _ in range(m):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            c00 = rng.randint(0, 500000000)
            c11 = rng.randint(0, 500000000)
            need = c00 + c11
            c01 = rng.randint(0, 1000000000)
            c10 = rng.randint(0, 1000000000)
            while c01 + c10 < need:
                c10 += need - (c01 + c10)
            edges.append((u, v, c00, c01, c10, c11))
        tuples.append((n, s, t, edges))
    return tuples
