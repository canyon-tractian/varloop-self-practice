SPEC = '''
kth_lex_topological_ordering_with_xor_priority(n, edges, labels, k)

Given a directed acyclic graph on vertices 0..n-1 and an integer xor-priority label for each vertex, output the kth smallest topological ordering under the lexicographic order defined by labels.

Input:
- n: number of vertices, 0 <= n <= 18.
- edges: list of [u, v], meaning u must appear before v. The graph is guaranteed acyclic.
- labels: list of n nonnegative integers, each at most 10^9.
- k: positive integer, at most 10^18.

Definitions:
- A topological ordering is a permutation of all vertices that respects every edge.
- For ordering p, define key(p) = tuple(labels[p[i]] for i in range(n)).
- Two orderings are ordered by key(p) lexicographically; if keys are equal, compare p lexicographically by vertex indices.
- The kth smallest ordering is 1-based. If k < 1 or k is larger than the number of topological orderings, return [].

Return value:
- A list of vertex indices, the kth smallest topological ordering.

Limits:
- n up to 18, edges up to n*(n-1)/2, labels up to 10^9, k up to 10^18.
- A correct solution must handle the largest cases in about one second.

Worked example:
kth_lex_topological_ordering_with_xor_priority(3, [[0, 2]], [5, 1, 3], 2)
returns [0, 1, 2].
'''

ENTRY = "kth_lex_topological_ordering_with_xor_priority"

def brute(n, edges, labels, k):
    adj = [[] for _ in range(n)]
    indeg = [0] * n
    for e in edges:
        u, v = e
        adj[u].append(v)
        indeg[v] += 1

    order = []
    current = list(indeg)

    def rec():
        if len(order) == n:
            yield tuple(order)
            return
        for v in range(n):
            if current[v] == 0 and v not in order:
                # v not in order is implied by current[v]==0? Not exactly; use used set instead.
                pass
        # placeholder, replaced below
        return

    # Simpler recursive implementation using a used set.
    used = [False] * n

    def rec2():
        if len(order) == n:
            yield tuple(order)
            return
        for v in range(n):
            if used[v]:
                continue
            ok = True
            for u in range(n):
                if not used[u]:
                    continue
                # check all edges u->v? We need indegree of v among used vertices.
            # Use indeg computed from edges to v.
            if current[v] != 0:
                continue
            used[v] = True
            order.append(v)
            for w in adj[v]:
                current[w] -= 1
            yield from rec2()
            for w in adj[v]:
                current[w] += 1
            order.pop()
            used[v] = False

    items = []
    for p in rec2():
        key = tuple(labels[v] for v in p)
        items.append((key, p))
    items.sort(key=lambda x: (x[0], x[1]))
    if not isinstance(k, int) or k < 1 or k > len(items):
        return []
    return list(items[k - 1][1])

def gen_small(rng):
    cases = [
        (0, [], [], 1),
        (0, [], [], 2),
        (1, [], [0], 1),
        (1, [], [0], 2),
        (2, [], [5, 5], 1),
        (2, [], [5, 5], 2),
        (2, [], [5, 5], 3),
        (2, [[0, 1]], [9, 1], 1),
        (2, [[0, 1]], [9, 1], 2),
        (3, [], [3, 1, 2], 1),
        (3, [], [3, 1, 2], 2),
        (3, [], [3, 1, 2], 6),
        (3, [], [3, 1, 2], 7),
        (3, [[0, 1], [1, 2]], [2, 2, 2], 1),
        (3, [[0, 1], [1, 2]], [2, 2, 2], 2),
        (3, [[0, 2]], [5, 1, 3], 2),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [4, 1, 3, 2], 1),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [4, 1, 3, 2], 3),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [4, 1, 3, 2], 100),
        (5, [], [1, 2, 3, 4, 5], 1),
        (5, [], [5, 4, 3, 2, 1], 1),
        (5, [], [1, 1, 1, 1, 1], 5),
        (5, [], [1, 1, 1, 1, 1], 120),
        (5, [], [1, 1, 1, 1, 1], 121),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [6, 5, 4, 3, 2, 1], 1),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [6, 5, 4, 3, 2, 1], 2),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append([i, j])
        labels = [rng.randint(0, 3) for _ in range(n)]
        cases.append((n, edges, labels, 1))
    return cases

def gen_large(rng):
    cases = []
    for k in (1, 12345, 987654321):
        n = 18
        labels = rng.sample(range(1, 1000), n)
        cases.append((n, [], labels, k))
    return cases
