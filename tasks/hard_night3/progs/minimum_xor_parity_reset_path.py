SPEC = '''
minimum_xor_parity_reset_path(n, s, t, edges, values, m, r)

Find a minimum-weight directed path from source s to sink t in a directed graph with vertices 0..n-1.

Arguments:
- n: number of vertices.
- s: source vertex.
- t: sink vertex.
- edges: list of (u, v, w), meaning a directed edge u -> v with nonnegative integer weight w.
- values: list of n nonnegative integer vertex values.
- m: a power of two, between 2 and 16 inclusive.
- r: an integer in [0, m-1], the forbidden residue class.

A path is a sequence v0, v1, ..., vk of distinct vertices with v0 = s, vk = t, and each consecutive pair is an edge. For a path, define the prefix xor after visiting j+1 vertices as:

    P_j = values[v0] xor values[v1] xor ... xor values[vj]

The path is valid only if, for every prefix j = 0..k, P_j % m != r.

Return the minimum total edge weight of a valid path, or None if no valid path exists.

Input limits:
- 1 <= n <= 1500
- 0 <= len(edges) <= 8000
- 0 <= values[i] < 2^20
- m in {2, 4, 8, 16}
- 0 <= r < m
- 0 <= w <= 10^9
- The solution must handle the largest sizes in about a second.

Worked example:
minimum_xor_parity_reset_path(3, 0, 2, [(0, 1, 5), (1, 2, 7), (0, 2, 20)], [1, 2, 3], 4, 2)

The path 0 -> 1 -> 2 has prefix xors 1, 3, 0, whose residues mod 4 are 1, 3, 0; none equals 2, and its weight is 5 + 7 = 12. The path 0 -> 2 has final prefix xor 1 xor 3 = 2, residue 2, so it is forbidden. Return 12.
'''

ENTRY = "minimum_xor_parity_reset_path"

def brute(n, s, t, edges, values, m, r):
    if s == t:
        return 0 if (values[s] % m) != r else None

    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    if (values[s] % m) == r:
        return None

    best = None
    visited = [False] * n
    visited[s] = True

    def rec(u, xor_acc, weight):
        nonlocal best
        if u == t:
            if best is None or weight < best:
                best = weight
            return
        for v, ew in adj[u]:
            if visited[v]:
                continue
            new_xor = xor_acc ^ values[v]
            if (new_xor % m) == r:
                continue
            visited[v] = True
            rec(v, new_xor, weight + ew)
            visited[v] = False

    rec(s, values[s], 0)
    return best

def gen_small(rng):
    return [
        (1, 0, 0, [], [5], 2, 1),
        (1, 0, 0, [], [4], 2, 1),
        (2, 0, 1, [], [0, 0], 2, 0),
        (2, 0, 1, [(0, 1, 3)], [0, 0], 2, 0),
        (2, 0, 1, [(0, 1, 3)], [1, 0], 2, 1),
        (2, 0, 1, [(0, 1, 3)], [1, 1], 2, 0),
        (2, 0, 1, [(0, 1, 3)], [1, 1], 2, 1),
        (2, 0, 1, [(0, 1, 3)], [0, 1], 2, 1),
        (2, 0, 1, [(0, 1, 3)], [0, 0], 2, 1),
        (3, 0, 2, [(0, 1, 5), (1, 2, 7), (0, 2, 20)], [1, 2, 3], 4, 2),
        (3, 0, 2, [(0, 1, 5), (1, 2, 7), (0, 2, 20)], [1, 2, 3], 4, 0),
        (3, 0, 2, [(0, 1, 5), (1, 2, 7), (0, 2, 20)], [1, 2, 3], 4, 3),
        (3, 0, 2, [(0, 1, 5), (1, 2, 7), (0, 2, 20)], [1, 2, 3], 4, 1),
        (4, 0, 3, [(0, 1, 4), (1, 2, 3), (2, 3, 2), (0, 2, 10), (1, 3, 8), (0, 3, 9)], [0, 1, 1, 0], 2, 1),
        (4, 0, 3, [(0, 1, 4), (1, 2, 3), (2, 3, 2), (0, 2, 10), (1, 3, 8), (0, 3, 9)], [0, 1, 1, 0], 2, 0),
        (3, 0, 2, [(0, 1, 1), (1, 0, 1), (1, 2, 1)], [0, 0, 0], 2, 1),
        (3, 0, 2, [(0, 0, 5), (0, 2, 7)], [0, 0, 0], 2, 1),
        (3, 0, 2, [(0, 2, 5), (0, 2, 9)], [0, 0, 0], 2, 1),
        (2, 0, 1, [(0, 1, 0)], [0, 0], 2, 1),
        (2, 0, 1, [(0, 1, 0)], [1, 1], 2, 1),
        (2, 0, 1, [(0, 1, 0)], [1, 0], 2, 0),
        (2, 0, 1, [(0, 1, 0)], [0, 1], 2, 0),
        (2, 0, 1, [(0, 1, 0)], [0, 1], 2, 1),
        (2, 0, 1, [(0, 1, 0)], [0, 0], 4, 3),
        (2, 0, 1, [(0, 1, 0)], [8, 0], 4, 0),
        (2, 0, 1, [(0, 1, 0)], [8, 4], 4, 0),
        (2, 0, 1, [(0, 1, 0)], [8, 1], 4, 1),
        (2, 0, 1, [(0, 1, 0)], [8, 2], 4, 2),
        (2, 0, 1, [(0, 1, 0)], [8, 2], 4, 3),
        (3, 0, 2, [(0, 1, 1), (1, 2, 1)], [0, 2, 3], 4, 2),
        (3, 0, 2, [(0, 1, 1), (1, 2, 1), (0, 2, 10)], [0, 2, 3], 4, 2),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 1500
        m = rng.choice([4, 8, 16])
        values = [rng.randrange(0, 1 << 20) for _ in range(n)]
        r = rng.randrange(m)
        if values[0] % m == r:
            r = (values[0] % m + 1) % m

        edges = [(i, i + 1, 1) for i in range(n - 1)]
        while len(edges) < 8000:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            edges.append((u, v, rng.randrange(1, 1000)))

        result.append((n, 0, n - 1, edges, values, m, r))
    return result
