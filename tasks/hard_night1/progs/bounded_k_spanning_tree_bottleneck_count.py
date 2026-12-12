import itertools

SPEC = '''
Task: bounded_k_spanning_tree_bottleneck_count(n, edges, k)

You are given a weighted directed graph on n vertices labeled 0, 1, ..., n-1.
Edges are triples (u, v, w), meaning an edge from u to v with integer weight w.
Edge direction is irrelevant for the tree definition: a spanning tree is a set of
exactly n-1 edges whose underlying undirected graph is a tree.
The bottleneck of a spanning tree is the maximum edge weight in it; the empty
spanning tree on one vertex has bottleneck 0.

Return value:
- If k is an integer, return the number of spanning trees whose bottleneck is at
  most k.
- If k is None, return the minimum bottleneck value over all spanning trees.
- If the graph has no spanning tree, return 0 when k is an integer and None when
  k is None.
- If n == 1, return 1 when k is an integer and 0 when k is None.

Rules:
- 1 <= n <= 150.
- 0 <= len(edges) <= 2000.
- 0 <= u, v < n and u != v.
- Edge weights are positive integers, 1 <= w <= 10^9.
- There is at most one edge for each unordered pair {u, v}.
- k is either None or an integer with 0 <= k <= 10^9.
- The returned count can be very large; return a Python integer.
- The solution must handle the largest allowed sizes in about one second.

Worked example:
bounded_k_spanning_tree_bottleneck_count(3, [(0, 1, 5), (1, 2, 3), (0, 2, 10)], 5)
returns 1, because only the tree using edges (0, 1, 5) and (1, 2, 3) has bottleneck at most 5.
With k=None it returns 5. With k=10 it returns 3.
'''

ENTRY = "bounded_k_spanning_tree_bottleneck_count"


def brute(n, edges, k):
    if n == 1:
        return 0 if k is None else 1
    if n < 1:
        return None if k is None else 0

    def find(parent, x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(parent, rank, a, b):
        ra, rb = find(parent, a), find(parent, b)
        if ra == rb:
            return False
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1
        return True

    best = None
    count = 0
    for combo in itertools.combinations(edges, n - 1):
        parent = list(range(n))
        rank = [0] * n
        bottleneck = 0
        ok = True
        for u, v, w in combo:
            if not union(parent, rank, u, v):
                ok = False
                break
            if w > bottleneck:
                bottleneck = w
        if not ok:
            continue
        roots = {find(parent, i) for i in range(n)}
        if len(roots) != 1:
            continue
        if k is None:
            if best is None or bottleneck < best:
                best = bottleneck
        else:
            if bottleneck <= k:
                count += 1
    if k is None:
        return best
    return count


def gen_small(rng):
    cases = [
        (1, [], None),
        (1, [], 0),
        (1, [], 10**9),
        (2, [(0, 1, 7)], None),
        (2, [(0, 1, 7)], 6),
        (2, [(0, 1, 7)], 7),
        (2, [(0, 1, 7)], 8),
        (2, [], None),
        (2, [], 10**9),
        (3, [(0, 1, 5), (1, 2, 3), (0, 2, 10)], None),
        (3, [(0, 1, 5), (1, 2, 3), (0, 2, 10)], 4),
        (3, [(0, 1, 5), (1, 2, 3), (0, 2, 10)], 5),
        (3, [(0, 1, 5), (1, 2, 3), (0, 2, 10)], 10),
        (3, [(0, 1, 1), (1, 2, 2)], None),
        (3, [(0, 1, 1), (1, 2, 2)], 1),
        (3, [(0, 1, 1), (1, 2, 2)], 2),
        (4, [(0, 1, 9), (1, 2, 1), (2, 3, 9)], None),
        (4, [(0, 1, 9), (1, 2, 1), (2, 3, 9)], 1),
        (4, [(0, 1, 9), (1, 2, 1), (2, 3, 9)], 9),
        (4, [(0, 1, 5), (0, 2, 5), (0, 3, 5)], None),
        (4, [(0, 1, 5), (0, 2, 5), (0, 3, 5)], 4),
        (4, [(0, 1, 5), (0, 2, 5), (0, 3, 5)], 5),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 0, 4)], None),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 0, 4)], 3),
        (4, [(0, 1, 1), (1, 2, 2), (2, 3, 3), (3, 0, 4)], 4),
        (4, [(0, 1, 1), (2, 3, 2)], None),
        (4, [(0, 1, 1), (2, 3, 2)], 5),
        (3, [(0, 1, 10**9), (1, 2, 1)], None),
        (3, [(0, 1, 10**9), (1, 2, 1)], 10**9 - 1),
        (3, [(0, 1, 10**9), (1, 2, 1)], 10**9),
    ]

    for _ in range(18):
        n = rng.randint(1, 5)
        if n == 1:
            cases.append((1, [], rng.choice([None, rng.randint(0, 5)])))
            continue
        max_edges = n * (n - 1) // 2
        m = rng.randint(0, min(max_edges, 6))
        pairs = list(itertools.combinations(range(n), 2))
        rng.shuffle(pairs)
        edges = [(u, v, rng.randint(1, 5)) for u, v in pairs[:m]]
        k = rng.choice([None, rng.randint(0, 6)])
        cases.append((n, edges, k))
    return cases


def gen_large(rng):
    cases = []
    for idx in range(3):
        n = 150
        edges = []
        seen = set()

        for i in range(1, n):
            j = rng.randint(0, i - 1)
            u, v = (j, i)
            key = (u, v)
            seen.add(key)
            edges.append((u, v, rng.randint(1, 1000)))

        target_m = 2000
        while len(edges) < target_m:
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            if u == v:
                continue
            key = (u, v) if u < v else (v, u)
            if key in seen:
                continue
            seen.add(key)
            edges.append((key[0], key[1], rng.randint(1, 1000)))

        if idx == 0:
            k = None
        elif idx == 1:
            k = 500
        else:
            k = 1000
        cases.append((n, edges, k))
    return cases
