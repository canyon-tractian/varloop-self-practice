SPEC = '''
minimum_xor_feedback_interval_rank(n, intervals, edges)

You are given a directed graph on vertices 0..n-1. Vertex i has an interval (l_i, r_i), with 0 <= l_i <= r_i. The xor rank of vertex i is l_i XOR r_i.

A directed cycle is xor-bad if the XOR of the xor ranks of the vertices in the cycle is 0.

Return the minimum total weight of a set of edges whose removal makes the remaining graph have no xor-bad directed cycle. If no removal is needed, return 0.

Arguments:
- n: nonnegative integer.
- intervals: list of n pairs (l_i, r_i).
- edges: list of triples (u, v, w), meaning a directed edge u -> v with positive integer weight w.

Return value:
- int: minimum total weight of removable edges.

Limits:
- 0 <= n <= 150
- 0 <= len(intervals) == n
- 0 <= l_i <= r_i <= 10^9
- 0 <= len(edges) <= 400
- 1 <= w <= 10^9
- The solution must handle the largest inputs in about one second.

Worked example:
minimum_xor_feedback_interval_rank(
    3,
    [(0, 1), (1, 2), (0, 2)],
    [(0, 1, 5), (1, 2, 7), (2, 0, 9)]
)
returns 5.

Reason: the xor ranks are 1, 3, and 2. The cycle 0 -> 1 -> 2 -> 0 has xor rank 1 XOR 3 XOR 2 = 0, so it is xor-bad. Removing the weight-5 edge 0 -> 1 eliminates it, and no cheaper edge can do so.
'''

ENTRY = "minimum_xor_feedback_interval_rank"


def brute(n, intervals, edges):
    keys = [l ^ r for l, r in intervals]

    def has_bad_cycle(rem_edges):
        adj = [[] for _ in range(n)]
        for u, v, _ in rem_edges:
            adj[u].append(v)

        for s in range(n):
            stack = [(s, (s,), keys[s])]
            while stack:
                u, path, x = stack.pop()
                for v in adj[u]:
                    if v == s:
                        if len(path) >= 2 and x == 0:
                            return True
                    elif v not in path:
                        stack.append((v, path + (v,), x ^ keys[v]))
        return False

    m = len(edges)
    best = None
    for mask in range(1 << m):
        rem = [edges[i] for i in range(m) if not ((mask >> i) & 1)]
        if not has_bad_cycle(rem):
            w = sum(edges[i][2] for i in range(m) if ((mask >> i) & 1))
            if best is None or w < best:
                best = w
    return best


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [(5, 7)], []),
        (2, [(0, 1), (1, 2)], [(0, 1, 4)]),
        (3, [(0, 1), (0, 2), (0, 4)], [(0, 1, 5), (1, 2, 6), (2, 0, 7)]),
        (3, [(0, 1), (1, 2), (0, 2)], [(0, 1, 5), (1, 2, 7), (2, 0, 9)]),
        (3, [(0, 1), (1, 2), (0, 2)], [(0, 1, 5), (1, 2, 5), (2, 0, 9)]),
        (4, [(0, 1), (0, 2), (0, 3), (0, 4)], [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 0, 4)]),
    ]

    while len(cases) < 30:
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(0, 5)
            intervals.append((l, r))
        edges = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.25:
                    edges.append((u, v, rng.randint(1, 9)))
        cases.append((n, intervals, edges))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10 ** 6)
            r = l + rng.randint(0, 10 ** 6)
            intervals.append((l, r))

        edges = []
        for u in range(n):
            for v in range(n):
                if u != v and rng.random() < 0.013:
                    edges.append((u, v, rng.randint(1, 10 ** 9)))
        cases.append((n, intervals, edges))
    return cases
