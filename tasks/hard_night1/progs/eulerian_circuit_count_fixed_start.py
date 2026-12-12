SPEC = '''
Task: count Eulerian circuits in a directed multigraph with a fixed start vertex and a fixed first edge, modulo an integer.

Function signature:
    eulerian_circuit_count_fixed_start(n, m, edges, start, first_edge, mod)

Input:
- n: number of vertices, indexed 0..n-1.
- m: number of edges.
- edges: list of m tuples (u, v), where u and v are vertex indices. Parallel edges are distinct by their list index. Loops are allowed.
- start: fixed starting vertex index.
- first_edge: index of the fixed first edge. If m == 0, first_edge must be -1. Otherwise 0 <= first_edge < m.
- mod: integer modulus, 2 <= mod <= 1000000007.

Return value:
- The number of Eulerian circuits modulo mod.

Definition:
An Eulerian circuit is a sequence of edge indices p_0, ..., p_{m-1} that uses every edge exactly once, satisfies p_0 == first_edge, and for every j, the edge p_j starts at the vertex where p_{j-1} ended, with p_{-1} meaning the fixed start vertex. Equivalently, set current = start; for each p_j in order, edges[p_j].u == current and current = edges[p_j].v; after all m edges, current == start. Loops satisfy this condition. Count distinct sequences of edge indices; parallel edges are distinct.

Rules:
- If m == 0, return 1 % mod.
- If first_edge is invalid for m > 0, return 0.
- If no such sequence exists, return 0.
- Count modulo mod.

Size limits:
- 1 <= n <= 150, 0 <= m <= 300, 0 <= start < n, -1 <= first_edge < m (with first_edge == -1 iff m == 0), 2 <= mod <= 1000000007.
- The largest inputs have n = 150 and m = 300. A correct solution must handle all three largest cases in about one second.

Worked example:
eulerian_circuit_count_fixed_start(2, 4, [(0, 1), (1, 0), (0, 1), (1, 0)], 0, 0, 1000000007) == 2
Reason: after the fixed first edge 0, the two parallel 1 -> 0 edges can be used in either order at the two visits to vertex 1, while edge 2 is forced; hence 2 sequences.
'''

ENTRY = "eulerian_circuit_count_fixed_start"

def brute(n, m, edges, start, first_edge, mod):
    import itertools
    if m == 0:
        return 1 % mod
    if not (0 <= first_edge < m):
        return 0
    count = 0
    for perm in itertools.permutations(range(m)):
        if perm[0] != first_edge:
            continue
        current = start
        ok = True
        for idx in perm:
            u, v = edges[idx]
            if u != current:
                ok = False
                break
            current = v
        if ok and current == start:
            count += 1
    return count % mod

def gen_small(rng):
    cases = [
        (1, 0, [], 0, -1, 1000000007),
        (1, 1, [(0, 0)], 0, 0, 1000000007),
        (2, 2, [(0, 1), (1, 0)], 0, 0, 1000000007),
        (2, 4, [(0, 1), (1, 0), (0, 1), (1, 0)], 0, 0, 1000000007),
        (2, 4, [(0, 1), (1, 0), (0, 1), (1, 0)], 0, 2, 1000000007),
        (2, 4, [(0, 1), (1, 0), (0, 1), (1, 0)], 0, 1, 1000000007),
        (2, 2, [(0, 1), (1, 0)], 0, 1, 1000000007),
        (2, 2, [(0, 1), (0, 1)], 0, 0, 1000000007),
        (3, 3, [(0, 1), (1, 2), (2, 0)], 0, 0, 1000000007),
        (3, 3, [(0, 1), (1, 2), (2, 0)], 0, 1, 1000000007),
        (3, 3, [(0, 1), (1, 2), (2, 0)], 0, 2, 1000000007),
        (2, 2, [(0, 0), (0, 0)], 0, 0, 1000000007),
        (2, 2, [(0, 0), (0, 0)], 0, 1, 1000000007),
        (2, 2, [(0, 1), (1, 0)], 0, 0, 2),
        (2, 4, [(0, 1), (1, 0), (0, 1), (1, 0)], 0, 0, 2),
        (2, 4, [(0, 1), (1, 0), (0, 1), (1, 0)], 0, 0, 3),
        (4, 2, [(0, 1), (2, 3)], 0, 0, 1000000007),
        (3, 4, [(0, 1), (1, 0), (1, 2), (2, 1)], 0, 0, 1000000007),
        (3, 4, [(0, 1), (1, 0), (1, 2), (2, 1)], 0, 2, 1000000007),
        (2, 3, [(0, 1), (1, 0), (0, 1)], 0, 0, 1000000007),
    ]
    for _ in range(12):
        n = rng.randint(1, 3)
        m = rng.randint(0, 5)
        edges = [(rng.randrange(n), rng.randrange(n)) for _ in range(m)]
        start = rng.randrange(n)
        first = rng.randrange(m) if m else -1
        mod = rng.choice([2, 3, 5, 1000000007])
        cases.append((n, m, edges, start, first, mod))
    for _ in range(10):
        n = rng.randint(2, 3)
        k = rng.randint(1, 2)
        edges = []
        for i in range(n):
            for _ in range(k):
                edges.append((i, (i + 1) % n))
        m = len(edges)
        start = 0
        first = rng.randrange(k)
        mod = rng.choice([2, 3, 1000000007])
        cases.append((n, m, edges, start, first, mod))
    return cases

def gen_large(rng):
    cases = []
    for mod in (1000000007, 998244353, 1000000003):
        n = 150
        edges = []
        for i in range(n):
            edges.append((i, (i + 1) % n))
            edges.append((i, (i + 1) % n))
        cases.append((n, len(edges), edges, 0, 0, mod))
    return cases
