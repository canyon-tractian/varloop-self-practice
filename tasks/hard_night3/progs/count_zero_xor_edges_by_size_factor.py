SPEC = '''
count_zero_xor_edges_by_size_factor(n, labels, edges, edge_weights, thresholds)

You are given an undirected graph with n vertices numbered 0 through n-1. Each vertex i has a nonnegative integer label labels[i]. The list edges contains m undirected edges; each edge is a list [u, v] with 0 <= u,v < n and u != v. Duplicate edges are allowed. edge_weights[e] is a positive integer weight for edges[e].

For edge e = [u, v], define:
- endpoint_xor(e) = labels[u] ^ labels[v]
- size_factor(e) = edge_weights[e] + labels[u] + labels[v]

An edge is a zero-xor edge when endpoint_xor(e) == 0.

For each threshold T in thresholds, count the zero-xor edges e such that size_factor(e) <= T.

Return a list of q integers, one for each threshold in thresholds, in the same order.

Limits:
- 1 <= n <= 5000
- 0 <= m <= 130000
- 1 <= q <= 6000
- 0 <= labels[i] < 1024
- 1 <= edge_weights[e] <= 1000000000
- 0 <= thresholds[j] <= 10001000
- The largest inputs must be handled in about one second.

Worked example:
n = 3
labels = [5, 5, 7]
edges = [[0, 1], [1, 2], [0, 2]]
edge_weights = [10, 3, 4]
thresholds = [0, 20, 21, 100]

Edge 0 has labels 5 and 5, so endpoint_xor = 0 and size_factor = 10 + 5 + 5 = 20.
Edges 1 and 2 have labels 5 and 7, so endpoint_xor != 0.
Answers: T=0 -> 0, T=20 -> 1, T=21 -> 1, T=100 -> 1.
Return [0, 1, 1, 1].
'''

ENTRY = "count_zero_xor_edges_by_size_factor"


def brute(n, labels, edges, edge_weights, thresholds):
    answers = []
    for threshold in thresholds:
        count = 0
        for e, edge in enumerate(edges):
            u, v = edge
            if labels[u] ^ labels[v] == 0:
                size_factor = edge_weights[e] + labels[u] + labels[v]
                if size_factor <= threshold:
                    count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        (1, [7], [], [], [0, 100]),
        (2, [1, 2], [[0, 1]], [5], [0, 5, 6, 100]),
        (2, [4, 4], [[0, 1]], [5], [0, 12, 13, 14, 100]),
        (3, [2, 2, 2], [[0, 1], [1, 2], [0, 2]], [1, 2, 3], [0, 5, 6, 7, 100]),
        (3, [1, 1, 2], [[0, 1], [1, 2], [0, 2]], [10, 1, 1], [0, 3, 12, 13, 100]),
        (2, [9, 9], [[0, 1], [0, 1]], [1, 2], [0, 19, 20, 100]),
        (4, [0, 0, 0, 0], [[0, 1], [2, 3]], [1, 2], [0, 1, 2, 3, 100]),
        (4, [3, 3, 3, 3], [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], [1, 2, 3, 4, 5, 6], [0, 7, 8, 9, 100]),
        (5, [5, 5, 5, 5, 5], [[0, 1], [2, 3], [4, 0]], [100, 100, 100], [0, 109, 110, 1000]),
        (2, [0, 0], [[0, 1]], [1], [0, 1, 2, 100]),
        (6, [1, 2, 3, 4, 5, 6], [[0, 1], [2, 3], [4, 5]], [1, 2, 3], [0, 10, 100]),
        (3, [8, 8, 8], [[0, 1], [1, 2]], [7, 8], [0, 23, 24, 25, 100]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        labels = [rng.randint(0, 3) for _ in range(n)]
        m = rng.randint(0, 6)
        edges = []
        edge_weights = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            while v == u:
                v = rng.randrange(n)
            edges.append([u, v])
            edge_weights.append(rng.randint(1, 6))
        q = rng.randint(1, 4)
        thresholds = [rng.randint(0, 25) for _ in range(q)]
        cases.append((n, labels, edges, edge_weights, thresholds))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        labels = [rng.randrange(0, 1024) for _ in range(n)]
        m = 130000
        edges = []
        edge_weights = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            while v == u:
                v = rng.randrange(n)
            edges.append([u, v])
            edge_weights.append(rng.randint(1, 1000000000))
        q = 6000
        thresholds = [rng.randint(0, 10001000) for _ in range(q)]
        cases.append((n, labels, edges, edge_weights, thresholds))
    return cases
