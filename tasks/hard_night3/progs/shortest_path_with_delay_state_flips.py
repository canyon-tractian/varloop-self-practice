SPEC = '''shortest_path_with_delay_state_flips(n, edges, start, target, k)

Given a directed graph with n vertices numbered 0 through n-1, a list of directed edges, a start vertex, a target vertex, and at most k state flips, find the minimum total delay from start to target.

Input format:
- n: integer number of vertices.
- edges: list of (u, v, delay_mode0, delay_mode1), meaning there is a directed edge from u to v. If the current mode is 0, traversing it costs delay_mode0; if the current mode is 1, traversing it costs delay_mode1.
- start: integer vertex.
- target: integer vertex.
- k: nonnegative integer maximum number of state flips.

Rules:
- The mode starts as 0 at start.
- Moving along an edge costs the delay for the current mode and does not change the mode.
- A state flip at a vertex costs 1 and toggles the mode. At most k flips may be used.
- Multiple edges and self loops are allowed.
- Delays are nonnegative integers.
- Return the minimum total delay as an integer, or None if target is unreachable from start.
- If start == target, the answer is 0.

Input size limits:
- 1 <= n <= 300
- 0 <= len(edges) <= 4000
- 0 <= k <= 4
- 0 <= delays <= 1000
- The largest allowed inputs must be solved in about a second.

Worked example:
n = 2
edges = [(0, 1, 5, 1)]
start = 0
target = 1
k = 1

Flip at vertex 0 for cost 1, then traverse the edge in mode 1 for cost 1. Total delay is 2. Return 2.
'''

ENTRY = "shortest_path_with_delay_state_flips"

def brute(n, edges, start, target, k):
    adj = [[] for _ in range(n)]
    for edge in edges:
        u, v, d0, d1 = edge
        adj[u].append((v, d0, d1))

    best = [None]
    visited = set()

    def dfs(v, mode, flips, cost):
        if v == target:
            if best[0] is None or cost < best[0]:
                best[0] = cost
            return
        state = (v, mode, flips)
        if state in visited:
            return
        visited.add(state)

        if flips < k:
            dfs(v, 1 - mode, flips + 1, cost + 1)

        for v2, d0, d1 in adj[v]:
            w = d0 if mode == 0 else d1
            dfs(v2, mode, flips, cost + w)

        visited.remove(state)

    dfs(start, 0, 0, 0)
    return best[0]

def gen_small(rng):
    cases = [
        (1, [], 0, 0, 0),
        (1, [], 0, 0, 3),
        (2, [], 0, 1, 0),
        (2, [(0, 1, 3, 4)], 0, 1, 0),
        (2, [(0, 1, 5, 1)], 0, 1, 0),
        (2, [(0, 1, 5, 1)], 0, 1, 1),
        (2, [(0, 1, 5, 1)], 0, 1, 2),
        (3, [(0, 1, 10, 1), (1, 2, 10, 1)], 0, 2, 1),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1), (0, 2, 2, 2)], 0, 2, 0),
        (2, [(0, 1, 2, 2), (0, 1, 2, 2)], 0, 1, 0),
        (2, [(0, 1, 0, 0)], 0, 1, 0),
        (2, [(0, 1, 10 ** 9, 10 ** 9)], 0, 1, 0),
        (3, [(0, 0, 5, 7), (0, 1, 1, 1)], 0, 1, 1),
        (3, [(0, 1, 4, 1), (1, 0, 4, 1), (1, 2, 4, 1)], 0, 2, 1),
        (4, [(0, 1, 1, 9), (1, 2, 1, 9), (2, 3, 1, 9)], 0, 3, 1),
        (3, [(0, 1, 2, 2), (1, 2, 2, 2), (0, 2, 5, 5)], 0, 2, 1),
        (3, [(0, 1, 8, 1), (1, 2, 8, 1), (0, 2, 20, 20)], 0, 2, 1),
        (2, [(0, 1, 1, 100)], 0, 1, 1),
        (2, [(0, 1, 100, 1)], 0, 1, 1),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 0, 1, 1)], 0, 2, 0),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 0, 1, 1)], 0, 0, 0),
        (3, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 0, 1, 1)], 0, 1, 2),
        (4, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 0, 1, 1)], 0, 3, 1),
        (3, [(0, 1, 1, 2), (1, 2, 2, 1)], 0, 2, 1),
        (3, [(0, 1, 2, 1), (1, 2, 1, 2)], 0, 2, 1),
    ]

    while len(cases) < 30:
        n = rng.randint(1, 4)
        k = rng.randint(0, 2)
        start = rng.randrange(n)
        target = rng.randrange(n)
        m = rng.randint(0, 4)
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            d0 = rng.randint(0, 5)
            d1 = rng.randint(0, 5)
            edges.append((u, v, d0, d1))
        cases.append((n, edges, start, target, k))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 300
        k = 4
        start = 0
        target = n - 1
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, rng.randint(1, 5), rng.randint(1, 5)))
        while len(edges) < 4000:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            edges.append((u, v, rng.randint(1, 20), rng.randint(1, 20)))
        cases.append((n, edges, start, target, k))
    return cases
