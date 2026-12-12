SPEC = '''
constrained_color_dijkstra(graph, colors, start, end, banned)

Given a directed graph with nonnegative integer edge weights, vertex colors, a start vertex, an end vertex, and a list of banned colors, return the cheapest path weight using only allowed vertices.

Arguments:
- graph: a list of adjacency lists. graph[i] is a list of (to, weight) tuples for every outgoing edge from vertex i. Vertices are 0 through len(graph)-1.
- colors: a list of length len(graph) giving each vertex's color.
- start: an integer vertex index.
- end: an integer vertex index.
- banned: a list of colors that may not be used by vertices on the path.

Rules:
- A vertex is allowed iff its color is not in banned.
- A path is a sequence of vertices v0, v1, ..., vk such that v0 = start, vk = end, each consecutive pair is a directed edge, and every vi is allowed.
- The path weight is the sum of the edge weights.
- If start == end and start is allowed, return 0.
- If start or end is banned, return None.
- If no allowed path exists, return None.
- Otherwise return the minimum path weight as an integer.

Input limits:
- 1 <= number of vertices <= 1500.
- 0 <= number of edges <= 15000.
- Edge weights are integers from 0 to 100.
- Vertex colors are integers from 0 to 4.
- banned has length at most 2.
- start and end are valid vertex indices.
- The solution must handle the largest sizes in about a second.

Worked example:
graph = [[(1, 4), (2, 1)], [(3, 1)], [(3, 1)], []]
colors = [0, 0, 0, 0]
start = 0
end = 3
banned = []
The cheapest allowed path is 0 -> 2 -> 3 with weight 1 + 1 = 2, so the return value is 2.
'''

ENTRY = "constrained_color_dijkstra"

def brute(graph, colors, start, end, banned):
    banned_set = set(banned)
    n = len(graph)

    if colors[start] in banned_set or colors[end] in banned_set:
        return None
    if start == end:
        return 0

    visited = [False] * n
    best = None

    def dfs(u, cost):
        nonlocal best
        if u == end:
            if best is None or cost < best:
                best = cost
            return
        visited[u] = True
        for v, w in graph[u]:
            if colors[v] in banned_set:
                continue
            if visited[v]:
                continue
            dfs(v, cost + w)
        visited[u] = False

    dfs(start, 0)
    return best

def gen_small(rng):
    tuples = [
        ([[]], [0], 0, 0, []),
        ([[]], [1], 0, 0, [1]),
        ([[(1, 5)], []], [0, 0], 0, 1, []),
        ([[(1, 5)], []], [0, 1], 0, 1, [1]),
        ([[(1, 5)], []], [1, 0], 0, 1, [1]),
        ([[], []], [0, 0], 0, 1, []),
        ([[(1, 0), (2, 0)], [(2, 0)], []], [0, 0, 0], 0, 2, []),
        ([[(1, 7), (1, 3)], []], [0, 0], 0, 1, []),
        ([[(1, 4), (2, 4)], [(3, 0)], [(3, 0)], []], [0, 0, 0, 0], 0, 3, []),
        ([[(1, 1), (2, 100)], [], [(3, 1)], []], [0, 1, 0, 0], 0, 3, [1]),
        ([[(1, 1)], [(2, 1)], []], [0, 1, 0], 0, 2, [1]),
        ([[(0, 0), (1, 2)], []], [0, 0], 0, 1, []),
        ([[(1, 9)], []], [0, 2], 0, 1, [3]),
        ([[(1, 5)], [(0, 5)]], [0, 1], 0, 0, [2]),
        ([[(1, 2), (3, 8)], [(2, 1)], [(3, 1)], []], [0, 0, 0, 0], 0, 3, []),
        ([[(1, 1)], [(2, 1)], [(3, 1)], []], [0, 0, 0, 0], 0, 3, []),
        ([[(1, 1), (2, 2)], [(3, 1)], [(3, 1)], []], [0, 0, 0, 0], 0, 3, []),
        ([[(1, 10), (2, 1)], [(3, 1)], [(3, 1)], []], [0, 1, 0, 0], 0, 3, [1]),
        ([[(1, 1), (2, 1)], [(2, 1)], [(1, 1)], []], [0, 0, 0], 0, 2, []),
        ([[(1, 0)], [(2, 0)], [(3, 0)], []], [0, 0, 0, 0], 0, 3, []),
    ]

    for _ in range(18):
        n = rng.randint(1, 6)
        m = rng.randint(0, 8)
        graph = [[] for _ in range(n)]
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            w = rng.randint(0, 9)
            graph[u].append((v, w))
        colors = [rng.randint(0, 2) for _ in range(n)]
        banned = [c for c in range(3) if rng.random() < 0.35]
        start = rng.randrange(n)
        end = rng.randrange(n)
        tuples.append((graph, colors, start, end, banned))

    return tuples

def gen_large(rng):
    tuples = []
    n = 1500
    m = 15000
    start = 0
    end = n - 1

    for k in range(3):
        banned_color = [3, 2, 4][k]
        banned = [banned_color]
        graph = [[] for _ in range(n)]

        # A guaranteed allowed backbone: even vertices, then the end vertex.
        for i in range(0, n - 1, 2):
            if i + 2 < n:
                graph[i].append((i + 2, 1))
            else:
                graph[i].append((end, 1))

        used = 750
        remaining = m - used
        for _ in range(remaining):
            u = rng.randrange(n)
            v = rng.randrange(n)
            w = rng.randint(0, 100)
            graph[u].append((v, w))

        colors = [0] * n
        for i in range(1, n):
            if i % 2 == 1 and i != end:
                colors[i] = banned_color

        tuples.append((graph, colors, start, end, banned))

    return tuples
