import random

SPEC = '''
dijkstra_with_vertex_parity_state(n, start, edges)

Given a directed weighted graph with vertices 0 through n-1 and start vertex `start`, compute the minimum total cost to reach every vertex in two parity states.

Each edge is a tuple `(u, v, w, b)`:
- `u` is the tail vertex and `v` is the head vertex.
- `w` is a nonnegative integer edge cost.
- `b` is either 0 or 1. If `b == 1`, traversing the edge is a forbidden toggle: it flips the parity bit. If `b == 0`, traversing the edge keeps the parity bit unchanged.

The parity state is whether an odd number of forbidden toggles has been traversed. The start vertex has parity 0 and cost 0. Traversing an edge adds `w` to the cost and flips parity exactly when `b == 1`.

Return a list `ans` of length `n`. `ans[v]` is a list `[cost_even, cost_odd]`, where `cost_even` is the minimum cost to reach vertex `v` with even parity and `cost_odd` is the minimum cost to reach vertex `v` with odd parity. If no path reaches `v` with a given parity, use `-1` for that entry.

Rules:
- Multiple edges and self-loops are allowed.
- `0 <= w <= 10**9`.
- `b` is always 0 or 1.
- The graph may be disconnected.
- The start vertex may have odd parity reachable only through an odd-length toggle cycle.
- Input size limits: `1 <= n <= 3000`, `0 <= len(edges) <= 30000`. The solution must handle the largest sizes in about a second.

Worked example:
`n = 3`, `start = 0`, `edges = [(0, 1, 4, 1), (1, 2, 3, 0), (0, 2, 10, 0)]`.
The answer is `[[0, -1], [-1, 4], [10, 7]]`.
Reason: vertex 1 is reachable only with odd parity at cost 4; vertex 2 is reachable with even parity at cost 10 via edge `(0, 2, 10, 0)` and with odd parity at cost 7 via `(0, 1, 4, 1)` then `(1, 2, 3, 0)`.
'''

ENTRY = "dijkstra_with_vertex_parity_state"


def brute(n, start, edges):
    INF = float("inf")
    adj = [[] for _ in range(n)]
    for u, v, w, b in edges:
        adj[u].append((v, w, b))

    dist = [[INF, INF] for _ in range(n)]
    dist[start][0] = 0

    # Bellman-Ford over the doubled parity graph. Obviously correct for small inputs.
    for _ in range(2 * n):
        changed = False
        for u in range(n):
            for p in (0, 1):
                du = dist[u][p]
                if du == INF:
                    continue
                for v, w, b in adj[u]:
                    np = p ^ b
                    nd = du + w
                    if nd < dist[v][np]:
                        dist[v][np] = nd
                        changed = True
        if not changed:
            break

    return [
        [-1 if dist[v][p] == INF else dist[v][p] for p in (0, 1)]
        for v in range(n)
    ]


def gen_small(rng):
    cases = [
        (1, 0, []),
        (2, 0, []),
        (2, 0, [(0, 1, 0, 0)]),
        (2, 0, [(0, 1, 5, 1)]),
        (2, 0, [(0, 1, 5, 1), (1, 0, 5, 1)]),
        (2, 0, [(0, 0, 7, 1)]),
        (2, 0, [(0, 0, 0, 1)]),
        (2, 0, [(0, 0, 3, 0)]),
        (3, 0, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 0, 1, 1)]),
        (3, 0, [(0, 1, 2, 0), (0, 2, 2, 0), (1, 2, 0, 0)]),
        (4, 0, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 0, 1, 1)]),
        (3, 1, [(1, 0, 9, 1), (0, 2, 4, 0), (2, 1, 2, 1)]),
        (3, 0, [(0, 1, 0, 1), (1, 0, 0, 1), (1, 2, 8, 0)]),
        (4, 2, [(2, 0, 5, 0), (0, 1, 5, 0), (1, 3, 5, 0), (3, 2, 5, 0)]),
        (5, 0, [(0, 1, 1, 0), (1, 2, 1, 0), (2, 3, 1, 0), (3, 4, 1, 0), (4, 0, 1, 1)]),
    ]

    while len(cases) < 25:
        n = rng.randint(1, 5)
        start = rng.randint(0, n - 1)
        m = rng.randint(0, 6)
        edges = []
        for _ in range(m):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            w = rng.choice([0, 1, 2, 5, 10, 100])
            b = rng.randint(0, 1)
            edges.append((u, v, w, b))
        cases.append((n, start, edges))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        start = 0
        m = 30000
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            w = rng.randint(1, 100)
            b = rng.randint(0, 1)
            edges.append((u, v, w, b))
        cases.append((n, start, edges))
    return cases
