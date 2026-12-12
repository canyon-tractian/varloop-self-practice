SPEC = '''
rolling_bottleneck_flow_min_cut(n, edges, s, t, forbidden)

You are given a directed multigraph with n nodes numbered 0..n-1.
edges is a list of tuples (u, v, capacity, color), meaning a directed edge from u to v with integer capacity and integer color. Parallel edges are allowed. s and t are distinct nodes. Colors are integers from 0 to 9. forbidden is a list of unordered pairs (a, b) of distinct colors that cannot both appear in the set of colors used by a feasible s-t flow.

A feasible s-t flow must satisfy ordinary flow conservation and edge capacity constraints, and the set of colors appearing on edges carrying positive flow must contain no forbidden pair. The bottleneck value of a feasible flow is the minimum capacity among edges carrying positive flow; a zero flow has bottleneck value 0.

Return the maximum bottleneck value over all feasible s-t flows. If no feasible s-t flow exists, return 0. The return value is an integer.

Input limits: 2 <= n <= 80, 0 <= len(edges) <= 300, 1 <= capacity <= 1000, 0 <= color <= 9, and forbidden contains only distinct color pairs. The solution must handle the largest sizes in about a second.

Worked example:
rolling_bottleneck_flow_min_cut(3, [(0, 1, 4, 0), (1, 2, 9, 1), (0, 2, 7, 2)], 0, 2, [(0, 1)])
returns 7, because the path 0 -> 1 -> 2 uses colors {0, 1}, which are forbidden, while the direct edge 0 -> 2 has capacity 7 and color 2.
'''

ENTRY = "rolling_bottleneck_flow_min_cut"

def brute(n, edges, s, t, forbidden):
    forbidden_set = set()
    for pair in forbidden:
        a, b = pair
        if a > b:
            a, b = b, a
        forbidden_set.add((a, b))

    colors = sorted({edge[3] for edge in edges})
    best = 0
    INF = 10 ** 9

    for mask in range(1, 1 << len(colors)):
        subset = [colors[i] for i in range(len(colors)) if ((mask >> i) & 1)]
        ok = True
        for i in range(len(subset)):
            for j in range(i + 1, len(subset)):
                a, b = subset[i], subset[j]
                if a > b:
                    a, b = b, a
                if (a, b) in forbidden_set:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue

        allowed = set(subset)
        adj = [[] for _ in range(n)]
        for u, v, cap, col in edges:
            if col in allowed:
                adj[u].append((v, cap, col))

        best_path = 0
        visited = [False] * n
        used = set()

        def dfs(u, bottleneck):
            nonlocal best_path
            if u == t:
                if bottleneck > best_path:
                    best_path = bottleneck
                return
            for v, cap, col in adj[u]:
                if visited[v]:
                    continue
                conflict = False
                for c in used:
                    a, b = (c, col) if c <= col else (col, c)
                    if (a, b) in forbidden_set:
                        conflict = True
                        break
                if conflict:
                    continue
                visited[v] = True
                used.add(col)
                dfs(v, min(bottleneck, cap))
                used.remove(col)
                visited[v] = False

        visited[s] = True
        dfs(s, INF)
        if best_path > best:
            best = best_path

    return best

def gen_small(rng):
    cases = [
        (2, [(0, 1, 5, 0)], 0, 1, []),
        (2, [], 0, 1, []),
        (2, [(0, 1, 1, 0)], 0, 1, [(0, 1)]),
        (3, [(0, 1, 4, 0), (1, 2, 9, 1)], 0, 2, [(0, 1)]),
        (3, [(0, 1, 4, 0), (1, 2, 9, 1)], 0, 2, []),
        (3, [(0, 1, 3, 0), (0, 1, 8, 1), (1, 2, 10, 2)], 0, 2, [(0, 1)]),
        (3, [(0, 1, 3, 0), (0, 1, 8, 1), (1, 2, 10, 2)], 0, 2, [(0, 1), (0, 2), (1, 2)]),
        (4, [(0, 1, 6, 0), (1, 2, 2, 1), (2, 3, 5, 2), (0, 2, 7, 2), (2, 3, 4, 0)], 0, 3, [(1, 2)]),
        (3, [(0, 1, 10, 0), (1, 0, 10, 0), (1, 2, 10, 0)], 0, 2, []),
        (3, [(0, 1, 2, 0), (0, 1, 2, 0), (1, 2, 2, 0)], 0, 2, []),
        (2, [(0, 1, 100, 3)], 0, 1, [(3, 4)]),
        (3, [(0, 1, 1, 0), (1, 2, 1, 1), (0, 2, 100, 2)], 0, 2, [(0, 1)]),
        (3, [(0, 1, 9, 0), (1, 2, 9, 0), (0, 2, 1, 1)], 0, 2, [(0, 1)]),
        (4, [(0, 1, 5, 0), (1, 2, 5, 1), (2, 3, 5, 2), (0, 3, 50, 3)], 0, 3, [(0, 1), (1, 2), (2, 3)]),
    ]

    for _ in range(20):
        n = rng.randint(2, 4)
        m = rng.randint(0, 6)
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            cap = rng.randint(1, 9)
            col = rng.randint(0, 2)
            edges.append((u, v, cap, col))
        s = 0
        t = n - 1
        forbidden = []
        for a in range(3):
            for b in range(a + 1, 3):
                if rng.random() < 0.25:
                    forbidden.append((a, b))
        cases.append((n, edges, s, t, forbidden))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        s = 0
        t = n - 1
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, 50, 0))
        while len(edges) < 300:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            cap = rng.randint(1, 1000)
            col = rng.randrange(10)
            edges.append((u, v, cap, col))
        forbidden = []
        for a in range(10):
            for b in range(a + 1, 10):
                if rng.random() < 0.12:
                    forbidden.append((a, b))
        cases.append((n, edges, s, t, forbidden))
    return cases
