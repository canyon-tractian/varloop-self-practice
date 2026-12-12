SPEC = '''
shortest_path_with_xor_delay_state(n, edges, source, sink, target_parity)

You are given a directed weighted graph with n nodes numbered 0 through n - 1.
edges is a list of directed edges (u, v, w, q), meaning from u to v with cost w and
delay parity q in {0, 1}. w is a nonnegative integer.

Build the expanded product graph whose vertices are pairs (node, parity), where parity
is the XOR of the q values of the edges traversed so far. From (u, p), traversing edge
(u, v, w, q) moves to (v, p XOR q) with cost w.

Find the minimum cost of a path from (source, 0) to (sink, target_parity).
Return that cost as an integer. Return -1 if no such path exists.

Rules:
- n is between 1 and 5000.
- edges has between 0 and 50000 edges.
- w is between 0 and 10^9.
- q and target_parity are in {0, 1}.
- The solution must handle the largest sizes in about one second.
- Return only a plain integer.

Worked example:
shortest_path_with_xor_delay_state(2, [(0, 1, 7, 1)], 0, 1, 1) returns 7,
because the single edge has cost 7 and parity 1.
shortest_path_with_xor_delay_state(2, [(0, 1, 7, 1)], 0, 1, 0) returns -1.
'''

ENTRY = "shortest_path_with_xor_delay_state"

def brute(n, edges, source, sink, target_parity):
    inf = float("inf")
    size = 2 * n
    adj = [[] for _ in range(size)]
    for u, v, w, q in edges:
        for p in (0, 1):
            adj[u * 2 + p].append((v * 2 + (p ^ q), w))
    dist = [inf] * size
    dist[source * 2] = 0
    for _ in range(size - 1):
        changed = False
        for i in range(size):
            if dist[i] == inf:
                continue
            for j, w in adj[i]:
                nd = dist[i] + w
                if nd < dist[j]:
                    dist[j] = nd
                    changed = True
        if not changed:
            break
    ans = dist[sink * 2 + target_parity]
    return -1 if ans == inf else ans

def gen_small(rng):
    cases = [
        (1, [], 0, 0, 0),
        (1, [], 0, 0, 1),
        (2, [], 0, 1, 0),
        (2, [(0, 1, 5, 0)], 0, 1, 0),
        (2, [(0, 1, 5, 1)], 0, 1, 1),
        (2, [(0, 1, 5, 1)], 0, 1, 0),
        (2, [(0, 1, 3, 0), (0, 1, 3, 1)], 0, 1, 0),
        (3, [(0, 1, 2, 1), (1, 2, 4, 1)], 0, 2, 0),
        (3, [(0, 1, 2, 1), (1, 2, 4, 1)], 0, 2, 1),
        (3, [(0, 1, 2, 1), (1, 2, 4, 0)], 0, 2, 1),
        (4, [(0, 1, 5, 0), (0, 2, 5, 0), (1, 3, 5, 0), (2, 3, 5, 0)], 0, 3, 0),
        (2, [(0, 1, 10 ** 9, 1)], 0, 1, 1),
        (2, [(0, 1, 0, 1), (1, 0, 0, 1)], 0, 1, 1),
        (2, [(0, 0, 0, 0), (0, 1, 2, 0)], 0, 1, 0),
        (2, [(0, 1, 9, 0)], 0, 1, 1),
        (3, [(0, 1, 1, 0)], 0, 2, 0),
    ]
    for _ in range(20):
        n = rng.randint(1, 5)
        m = rng.randint(0, 8)
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            w = rng.randint(0, 20)
            q = rng.randint(0, 1)
            edges.append((u, v, w, q))
        source = rng.randrange(n)
        sink = rng.randrange(n)
        target = rng.randint(0, 1)
        cases.append((n, edges, source, sink, target))
    return cases

def gen_large(rng):
    cases = []
    for target in (0, 1, 0):
        n = 5000
        m = 50000
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            w = rng.randint(1, 10 ** 9)
            q = rng.randint(0, 1)
            edges.append((u, v, w, q))
        cases.append((n, edges, 0, n - 1, target))
    return cases
