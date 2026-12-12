import random
import itertools

SPEC = '''
minimum_feedback_cost_xor_dependency_schedule(n, edges, target_parity)

You are given a directed weighted graph on vertices 0..n-1. Each edge is a tuple
(u, v, w, p), meaning a directed edge from u to v with nonnegative integer cost w
and parity bit p in {0, 1}. target_parity is in {0, 1}.

A directed cycle's parity is the xor of the p values of its edges.
The graph is scheduleable iff every directed cycle has parity equal to target_parity.
Return the minimum total cost of edges whose removal makes the graph scheduleable.
If the graph is already scheduleable, return 0. Removing all edges always makes it
scheduleable, so a finite answer always exists.

Rules:
- Vertices are 0..n-1. Edges may be absent; duplicate edges are allowed.
- w is an integer in [0, 10^9]. p and target_parity are in {0, 1}.
- Return one integer.
- Input limits: n <= 200, m <= 600, and the solution must handle the largest
  inputs in about one second.
- Arguments and return values are plain Python literals.

Worked example:
n = 3
edges = [(0, 1, 4, 1), (1, 2, 6, 1), (2, 0, 8, 1)]
target_parity = 0
The only cycle has parity 1 xor 1 xor 1 = 1, which is not 0. Removing any one
edge breaks the cycle; the cheapest edge on it costs 4. Return 4.
'''

ENTRY = "minimum_feedback_cost_xor_dependency_schedule"


def brute(n, edges, target_parity):
    m = len(edges)

    def scheduleable(edges_now):
        adj = [[] for _ in range(n)]
        for u, v, w, p in edges_now:
            adj[u].append((v, p))

        def dfs(start, u, par, visited):
            for v, p in adj[u]:
                if v == start:
                    if (par ^ p) != target_parity:
                        return False
                    continue
                if not visited[v]:
                    visited[v] = True
                    if not dfs(start, v, par ^ p, visited):
                        return False
                    visited[v] = False
            return True

        for s in range(n):
            visited = [False] * n
            visited[s] = True
            if not dfs(s, s, 0, visited):
                return False
        return True

    subsets = []
    for r in range(m + 1):
        for idxs in itertools.combinations(range(m), r):
            cost = sum(edges[i][2] for i in idxs)
            subsets.append((cost, idxs))
    subsets.sort(key=lambda item: (item[0], item[1]))

    for cost, idxs in subsets:
        removed = set(idxs)
        remaining = [edge for i, edge in enumerate(edges) if i not in removed]
        if scheduleable(remaining):
            return cost
    return sum(edge[2] for edge in edges)


def gen_small(rng):
    cases = [
        (0, [], 0),
        (0, [], 1),
        (1, [], 0),
        (1, [], 1),
        (2, [(0, 1, 5, 0)], 0),
        (2, [(0, 1, 5, 1)], 1),
        (2, [(0, 1, 5, 1), (1, 0, 7, 1)], 0),
        (2, [(0, 1, 5, 1), (1, 0, 7, 1)], 1),
        (3, [(0, 1, 1, 1), (1, 2, 2, 1), (2, 0, 3, 1)], 1),
        (3, [(0, 1, 1, 1), (1, 2, 2, 1), (2, 0, 3, 1)], 0),
        (3, [(0, 1, 5, 0), (1, 2, 5, 0), (2, 0, 5, 0)], 1),
        (3, [(0, 1, 5, 0), (1, 2, 5, 0), (2, 0, 5, 0)], 0),
        (1, [(0, 0, 4, 1)], 0),
        (1, [(0, 0, 4, 1)], 1),
        (1, [(0, 0, 4, 0)], 0),
        (2, [(0, 1, 0, 1), (1, 0, 0, 1)], 1),
        (2, [(0, 1, 10 ** 9, 1), (1, 0, 10 ** 9, 1)], 1),
        (2, [(0, 1, 10 ** 9, 1), (1, 0, 10 ** 9, 1)], 0),
        (4, [(0, 1, 3, 1), (1, 2, 3, 1), (2, 3, 3, 1), (3, 0, 3, 1)], 0),
        (4, [(0, 1, 3, 1), (1, 2, 3, 1), (2, 3, 3, 1), (3, 0, 3, 1)], 1),
        (3, [(0, 1, 2, 0), (1, 2, 2, 0), (2, 0, 2, 0)], 0),
        (3, [(0, 1, 2, 1), (1, 2, 2, 1), (2, 0, 2, 1)], 1),
        (5, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 4, 1, 1), (4, 0, 1, 1)], 0),
        (5, [(0, 1, 1, 1), (1, 2, 1, 1), (2, 3, 1, 1), (3, 4, 1, 1), (4, 0, 1, 1)], 1),
        (4, [(0, 1, 9, 1), (1, 2, 9, 1), (2, 3, 9, 1), (3, 0, 9, 1), (0, 2, 1, 0)], 0),
    ]

    for _ in range(35):
        n = rng.randint(0, 5)
        m = rng.randint(0, 7)
        edges = []
        for _ in range(m):
            if n == 0:
                u = v = 0
            else:
                u = rng.randint(0, n - 1)
                v = rng.randint(0, n - 1)
            w = rng.choice([0, 1, 2, 5, 10, 100])
            p = rng.randint(0, 1)
            edges.append((u, v, w, p))
        cases.append((n, edges, rng.randint(0, 1)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        k = 50
        edges = []

        # One cycle on vertices 0..k-1; its parity is k mod 2 = 0.
        for i in range(k):
            j = (i + 1) % k
            w = 10 + (i % 5)
            edges.append((i, j, w, 1))

        # Many acyclic edges inside vertices k..n-1, always from lower to higher index.
        idxs = list(range(k, n))
        pairs = []
        seen = set()
        while len(pairs) < 550:
            a = rng.randrange(len(idxs))
            b = rng.randrange(len(idxs))
            if a == b:
                continue
            i, j = sorted((idxs[a], idxs[b]))
            if i == j or (i, j) in seen:
                continue
            seen.add((i, j))
            pairs.append((i, j))
        for i, j in pairs:
            w = rng.choice([1, 2, 3, 10, 100])
            p = rng.randint(0, 1)
            edges.append((i, j, w, p))

        cases.append((n, edges, 1))
    return cases
