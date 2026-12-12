SPEC = '''
Task: minimum_xor_partition_cost_path

Signature:
minimum_xor_partition_cost_path(n, values, edges, source, sink)

Input:
- n is a positive integer, the number of vertices.
- values is a list of n integers a_0, ..., a_{n-1}. Each a_i is in [0, 1023].
- edges is a list of triples (u, v, cost), where 0 <= u, v < n, cost is an integer in [0, 1000000].
- The graph is a directed acyclic graph. Edges may go from lower index to higher index, but the function must work for any valid DAG.
- source and sink are vertex indices in [0, n-1].

Definition:
For a path p = v_0, v_1, ..., v_t from source to sink, define prefix xors:
- x_0 = a_{v_0}
- for t >= 1, x_t = x_{t-1} xor a_{v_t}

The xor prefix balance of p is:
- sum_{t=1..t} abs(x_t - x_{t-1})

The total cost of p is:
- xor prefix balance of p + sum of cost over every edge on p

Return:
- The minimum total cost over all source-to-sink paths as an integer.
- If there is no source-to-sink path, return -1.
- If source == sink, the empty path has cost 0, so return 0.
- If multiple paths have the same minimum cost, return that cost.

Limits:
- n <= 1200
- len(edges) <= 6000
- 0 <= a_i <= 1023
- 0 <= cost <= 1000000
- The largest inputs must be handled in about one second.

Worked example:
minimum_xor_partition_cost_path(
    3,
    [1, 2, 3],
    [(0, 1, 5), (1, 2, 7), (0, 2, 100)],
    0,
    2
)
returns 17.

Reason:
- Path 0 -> 1 -> 2: x_0 = 1, x_1 = 1 xor 2 = 3, x_2 = 3 xor 3 = 0.
  Balance = abs(3 - 1) + abs(0 - 3) = 2 + 3 = 5.
  Edge cost = 5 + 7 = 12.
  Total = 5 + 12 = 17.
- Path 0 -> 2: x_0 = 1, x_1 = 1 xor 3 = 2.
  Balance = abs(2 - 1) = 1.
  Edge cost = 100.
  Total = 101.
- Minimum is 17.
'''

ENTRY = "minimum_xor_partition_cost_path"


def brute(n, values, edges, source, sink):
    adj = [[] for _ in range(n)]
    for u, v, cost in edges:
        adj[u].append((v, cost))

    best = None

    def dfs(u, x_prefix, cost):
        nonlocal best
        if u == sink:
            if best is None or cost < best:
                best = cost
            return
        for v, edge_cost in adj[u]:
            x_new = x_prefix ^ values[v]
            balance = abs(x_new - x_prefix)
            dfs(v, x_new, cost + edge_cost + balance)

    if source == sink:
        return 0
    dfs(source, values[source], 0)
    if best is None:
        return -1
    return best


def gen_small(rng):
    tuples = [
        (1, [0], [], 0, 0),
        (1, [1023], [], 0, 0),
        (2, [0, 0], [(0, 1, 0)], 0, 1),
        (2, [1023, 1023], [(0, 1, 999999)], 0, 1),
        (3, [1, 2, 3], [(0, 1, 5), (1, 2, 7), (0, 2, 100)], 0, 2),
        (3, [0, 0, 0], [(0, 1, 5), (1, 2, 5), (0, 2, 10)], 0, 2),
        (3, [0, 0, 0], [(0, 1, 5), (1, 2, 5)], 0, 2),
        (3, [1, 2, 3], [(0, 1, 1)], 0, 2),
        (4, [7, 8, 9, 10], [(0, 1, 2), (1, 2, 3), (2, 3, 4)], 0, 3),
        (4, [1, 2, 3, 4], [(0, 1, 10), (0, 2, 1), (1, 3, 10), (2, 3, 1)], 0, 3),
        (4, [5, 5, 5, 5], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 2, 100), (1, 3, 100)], 0, 3),
        (5, [0, 1, 2, 3, 4], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 0, 4),
        (5, [15, 14, 13, 12, 11], [(0, 2, 3), (2, 4, 4), (0, 4, 100)], 0, 4),
        (4, [3, 6, 9, 12], [(0, 1, 0), (1, 2, 0), (2, 3, 0)], 0, 3),
        (4, [3, 6, 9, 12], [(0, 1, 0), (1, 2, 0), (2, 3, 0), (0, 3, 0)], 0, 3),
        (3, [9, 9, 9], [(0, 1, 7), (1, 2, 7), (0, 2, 7)], 0, 2),
        (3, [9, 9, 9], [(0, 1, 7), (1, 2, 7), (0, 2, 7), (0, 1, 1)], 0, 2),
        (2, [4, 4], [(0, 1, 5), (0, 1, 2)], 0, 1),
        (6, [1, 2, 3, 4, 5, 6], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1)], 0, 5),
        (6, [0, 0, 0, 0, 0, 0], [(0, 2, 1), (2, 4, 1), (4, 5, 1), (0, 5, 100)], 0, 5),
        (5, [1023, 0, 1023, 0, 1023], [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 0, 4),
        (5, [1023, 0, 1023, 0, 1023], [(0, 4, 1)], 0, 4),
        (4, [1, 0, 1, 0], [(0, 1, 2), (1, 2, 2), (2, 3, 2), (0, 2, 2), (1, 3, 2)], 0, 3),
        (4, [2, 1, 2, 1], [(0, 1, 3), (1, 2, 3), (2, 3, 3), (0, 2, 3), (1, 3, 3), (0, 3, 3)], 0, 3),
    ]

    while len(tuples) < 30:
        n = rng.randint(1, 6)
        values = [rng.randint(0, 15) for _ in range(n)]
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append((i, j, rng.randint(0, 20)))
        source = rng.randrange(n)
        sink = rng.randrange(n)
        tuples.append((n, values, edges, source, sink))

    return tuples


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 1200
        values = [rng.randint(0, 1023) for _ in range(n)]
        edges = []
        for i in range(n - 1):
            edges.append((i, i + 1, rng.randint(0, 1000000)))
        while len(edges) < 6000:
            i = rng.randrange(n - 1)
            j = rng.randrange(i + 1, n)
            if j == i + 1:
                continue
            edges.append((i, j, rng.randint(0, 1000000)))
        out.append((n, values, edges, 0, n - 1))
    return out
