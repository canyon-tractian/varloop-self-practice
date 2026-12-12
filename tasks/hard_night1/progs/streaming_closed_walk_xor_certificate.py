SPEC = '''
streaming_closed_walk_xor_certificate(n, edges, start, target_xor)

You are given a directed multigraph with vertices 0..n-1, presented edge by edge.
Each edge is a triple (u, v, label), where u and v are vertex indices and label is a
nonnegative integer smaller than 2^32. A closed walk W starts and ends at `start`,
uses each edge at most once, and the XOR of the labels of the edges used by W equals
`target_xor`.

Return a list of vertex indices representing W, with first element equal to last
element equal to `start`, or None if no such nonempty closed walk exists.

Rules:
- 0 <= n <= 5000.
- 0 <= len(edges) <= 10000.
- 0 <= label < 2^32 and 0 <= target_xor < 2^32.
- 0 <= start < n.
- W must use at least one edge.
- The used edges must form a balanced directed subgraph reachable from `start`;
  equivalently, a closed walk from `start` can use exactly those edges.
- The solution must handle the largest sizes in about one second.

Worked example:
n = 3
edges = [(0, 1, 1), (1, 2, 2), (2, 0, 3)]
start = 0
target_xor = 0
The labels XOR to 1 ^ 2 ^ 3 = 0, so the answer is [0, 1, 2, 0].
'''

ENTRY = "streaming_closed_walk_xor_certificate"


def brute(n, edges, start, target_xor):
    m = len(edges)

    def find_euler_circuit(adj):
        iterators = [iter(adj[i]) for i in range(n)]
        stack = [start]
        path = []
        while stack:
            u = stack[-1]
            advanced = False
            for v in iterators[u]:
                stack.append(v)
                advanced = True
                break
            if not advanced:
                path.append(stack.pop())
        path.reverse()
        return path

    for mask in range(1, 1 << m):
        adj = [[] for _ in range(n)]
        indeg = [0] * n
        outdeg = [0] * n
        incident = set()
        xor = 0
        for i, (u, v, label) in enumerate(edges):
            if (mask >> i) & 1:
                adj[u].append(v)
                indeg[v] += 1
                outdeg[u] += 1
                incident.add(u)
                incident.add(v)
                xor ^= label
        if xor != target_xor:
            continue
        if any(indeg[i] != outdeg[i] for i in range(n)):
            continue
        visited = set()
        stack = [start]
        while stack:
            u = stack.pop()
            if u in visited:
                continue
            visited.add(u)
            for v in adj[u]:
                if v not in visited:
                    stack.append(v)
        if len(visited) != len(incident):
            continue
        return find_euler_circuit(adj)
    return None


def gen_small(rng):
    return [
        (1, [], 0, 0),
        (1, [(0, 0, 5)], 0, 5),
        (1, [(0, 0, 5)], 0, 6),
        (2, [(0, 1, 1)], 0, 1),
        (2, [(0, 1, 1), (1, 0, 1)], 0, 0),
        (2, [(0, 1, 1), (1, 0, 2)], 0, 3),
        (3, [(0, 1, 1), (1, 2, 2), (2, 0, 3)], 0, 0),
        (3, [(0, 1, 1), (1, 2, 2), (2, 0, 3)], 0, 1),
        (3, [(0, 1, 0), (1, 0, 0)], 0, 0),
        (3, [(0, 1, 7), (1, 2, 7), (2, 0, 7)], 0, 7),
        (3, [(0, 1, 7), (1, 2, 7), (2, 0, 7)], 0, 0),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)], 0, 0),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1)], 0, 1),
        (2, [(0, 1, 1), (0, 1, 1), (1, 0, 0), (1, 0, 0)], 0, 0),
        (4, [(0, 1, 1), (1, 0, 1), (2, 3, 2), (3, 2, 2)], 0, 0),
        (4, [(0, 1, 1), (1, 0, 1), (2, 3, 2), (3, 2, 0)], 0, 2),
        (4, [(0, 1, 1), (1, 0, 1), (2, 3, 2), (3, 2, 0)], 2, 2),
        (1, [(0, 0, 0)], 0, 0),
        (1, [(0, 0, 9)], 0, 9),
        (1, [(0, 0, 9)], 0, 8),
        (1, [(0, 0, 4294967295)], 0, 4294967295),
        (2, [(0, 1, 4294967295), (1, 0, 4294967295)], 0, 0),
        (3, [(0, 1, 1), (1, 2, 2), (2, 0, 4)], 0, 7),
        (3, [(0, 1, 1), (1, 2, 2), (2, 0, 4)], 0, 0),
        (4, [(0, 1, 1), (1, 0, 1), (1, 2, 2), (2, 1, 3)], 0, 1),
    ]


def gen_large(rng):
    n = 5000
    labels = [rng.getrandbits(32) for _ in range(n)]
    edges1 = [(i, (i + 1) % n, labels[i]) for i in range(n)]
    target1 = 0
    for x in labels:
        target1 ^= x

    labels2 = [rng.getrandbits(32) for _ in range(n + 2)]
    edges2 = [(i, (i + 1) % n, labels2[i]) for i in range(n)]
    edges2.append((0, 1, labels2[n]))
    edges2.append((1, 0, labels2[n + 1]))
    target2 = 0
    for x in labels2:
        target2 ^= x

    edges3 = [(i, (i + 1) % n, 0) for i in range(n)]
    target3 = 1

    return [
        (n, edges1, 0, target1),
        (n, edges2, 0, target2),
        (n, edges3, 0, target3),
    ]
