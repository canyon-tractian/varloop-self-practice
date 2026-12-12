SPEC = '''
bottleneck_path_count_by_threshold(n, edges, source, sink, thresholds)

You are given a weighted directed acyclic graph with vertices 0, 1, ..., n-1.
`edges` is a list of `(u, v, w)` triples, where `u` and `v` are valid vertex indices and `w` is a nonnegative integer edge weight. Parallel edges are distinct edges. `source` and `sink` are valid vertices with `source != sink`.

The bottleneck weight of a source-to-sink path is the minimum weight of the edges on that path.

Return a list of integers of the same length as `thresholds`. The i-th returned integer is the number of source-to-sink paths whose bottleneck weight is at most `thresholds[i]`. Counts may be very large; return exact integer counts.

Rules:
- `n` is at most 1500.
- `edges` has at most 12000 entries.
- `thresholds` has at most 150 entries.
- Edge weights are integers from 0 to 100.
- `thresholds` may be unsorted and may contain duplicates.
- The graph is guaranteed acyclic.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
`n = 4`
`edges = [(0, 1, 5), (1, 3, 5), (0, 2, 1), (2, 3, 2)]`
`source = 0`
`sink = 3`
`thresholds = [1, 2, 5]`

The two paths are:
- `0 -> 1 -> 3`, bottleneck `5`
- `0 -> 2 -> 3`, bottleneck `1`

So the returned list is `[1, 1, 2]`.
'''

ENTRY = "bottleneck_path_count_by_threshold"

def brute(n, edges, source, sink, thresholds):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))

    counts = [0 for _ in thresholds]
    INF = float("inf")

    def dfs(u, bottleneck):
        if u == sink:
            for i, t in enumerate(thresholds):
                if bottleneck <= t:
                    counts[i] += 1
            return
        for v, w in adj[u]:
            dfs(v, bottleneck if bottleneck < w else w)

    dfs(source, INF)
    return counts

def gen_small(rng):
    cases = [
        (2, [(0, 1, 5)], 0, 1, [0, 5, 10]),
        (2, [], 0, 1, [0, 10]),
        (3, [(0, 1, 1), (1, 2, 1)], 0, 2, [0, 1, 2]),
        (3, [(0, 1, 2), (1, 2, 1)], 0, 2, [1, 2]),
        (4, [(0, 1, 5), (0, 2, 1), (1, 3, 1), (2, 3, 10)], 0, 3, [1, 5, 10]),
        (3, [(0, 1, 1), (0, 1, 2), (1, 2, 1)], 0, 2, [1, 2]),
        (3, [(0, 1, 2), (1, 2, 2)], 0, 2, [2]),
        (2, [(0, 1, 0)], 0, 1, [0]),
        (2, [(0, 1, 1)], 0, 1, []),
        (2, [(0, 1, 1)], 0, 1, [-1]),
        (2, [(0, 1, 1)], 0, 1, [10 ** 9]),
        (4, [(0, 1, 1), (2, 3, 1)], 0, 3, [1]),
        (3, [(0, 1, 1)], 0, 2, [1]),
        (4, [(0, 1, 3), (0, 2, 4), (1, 3, 2), (2, 3, 1)], 0, 3, [1, 2, 3, 4]),
        (5, [(0, 1, 2), (0, 2, 1), (1, 3, 1), (2, 3, 2), (3, 4, 1)], 0, 4, [1, 2]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 1)], 0, 3, [1]),
        (4, [(0, 1, 2), (1, 2, 2), (2, 3, 2), (0, 3, 5)], 0, 3, [2, 5]),
        (3, [(0, 1, 1), (0, 2, 1), (1, 2, 1)], 0, 2, [1]),
        (4, [(0, 1, 1), (0, 2, 1), (1, 3, 1), (2, 3, 1)], 0, 3, [1]),
        (5, [(0, 1, 1), (0, 2, 2), (1, 3, 2), (2, 3, 1), (3, 4, 1)], 0, 4, [1, 2]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 0, 3, [0, 1]),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 0, 3, [2]),
        (3, [(0, 1, 1), (1, 2, 1)], 0, 2, [1, 1]),
        (2, [(0, 1, 7)], 0, 1, [6, 7]),
        (2, [(0, 1, 7)], 0, 1, [8]),
    ]

    while len(cases) < 30:
        n = rng.randint(2, 5)
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edges.append((u, v, rng.randint(0, 3)))
        thresholds = [rng.randint(-1, 4) for _ in range(rng.randint(0, 4))]
        cases.append((n, edges, 0, n - 1, thresholds))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        layers = 187
        width = 8
        source = layers * width
        sink = source + 1

        edges = []
        for j in range(width):
            edges.append((source, j, rng.randint(1, 100)))

        for i in range(layers - 1):
            a = i * width
            b = (i + 1) * width
            for u in range(width):
                for v in range(width):
                    edges.append((a + u, b + v, rng.randint(1, 100)))

        last = (layers - 1) * width
        for u in range(width):
            edges.append((last + u, sink, rng.randint(1, 100)))

        while len(edges) < 12000:
            i = rng.randrange(layers - 1)
            u = rng.randrange(width)
            v = rng.randrange(width)
            edges.append((i * width + u, (i + 1) * width + v, rng.randint(1, 100)))

        thresholds = [rng.randint(1, 100) for _ in range(150)]
        cases.append((n, edges, source, sink, thresholds))

    return cases
