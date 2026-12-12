import random
import itertools

SPEC = '''
minimum_skew_partition_to_equalize_edge_boundaries(n, parent, weights, target_bound)

You are given a rooted tree on n nodes labeled 0..n-1, rooted at 0. parent[0] is -1 and parent[i] < i for i >= 1. Edge i (for i >= 1) connects i to parent[i], and weights[i-1] is its positive integer weight.

Color every edge either 0 or 1. Let W_k be the sum of weights of edges colored k. The coloring is valid iff abs(W_0 - W_1) <= target_bound.

For color k, a node v is a k-boundary node iff at least one edge incident to v is colored with the opposite color (for the root, incident edges are its child edges). Let F_k be the forest formed by nodes and edges colored k. A k-boundary path is a path in F_k whose two endpoints are k-boundary nodes. Since F_k is a forest, the number b_k of k-boundary paths equals, summed over connected components C of F_k, binom(|C ∩ {k-boundary nodes}|, 2). The skew of a coloring is abs(b_0 - b_1).

Return the minimum skew over all valid colorings. Return -1 if no coloring is valid. For n = 1 the answer is 0.

Input limits: 1 <= n <= 2000; weights are positive integers <= 100; target_bound is a nonnegative integer; parent is a valid rooted-tree parent array. The solution must handle the largest sizes in about a second.

Worked example:
minimum_skew_partition_to_equalize_edge_boundaries(3, [-1, 0, 1], [5, 7], 2)
returns 0.
'''

ENTRY = "minimum_skew_partition_to_equalize_edge_boundaries"

def brute(n, parent, weights, target_bound):
    adj = [[] for _ in range(n)]
    for i in range(1, n):
        p = parent[i]
        adj[p].append((i, i))
        adj[i].append((p, i))

    best = None
    for coloring in itertools.product([0, 1], repeat=n - 1):
        w0 = 0
        w1 = 0
        for i in range(1, n):
            if coloring[i - 1] == 0:
                w0 += weights[i - 1]
            else:
                w1 += weights[i - 1]
        if abs(w0 - w1) > target_bound:
            continue

        boundary = [set(), set()]
        for v in range(n):
            incident = [coloring[e - 1] for _, e in adj[v]]
            for k in (0, 1):
                if any(c != k for c in incident):
                    boundary[k].add(v)

        counts = []
        for k in (0, 1):
            f_adj = [[] for _ in range(n)]
            for i in range(1, n):
                if coloring[i - 1] == k:
                    p = parent[i]
                    f_adj[p].append(i)
                    f_adj[i].append(p)

            seen = [False] * n
            total = 0
            for start in range(n):
                if seen[start]:
                    continue
                stack = [start]
                seen[start] = True
                component = []
                while stack:
                    u = stack.pop()
                    component.append(u)
                    for v in f_adj[u]:
                        if not seen[v]:
                            seen[v] = True
                            stack.append(v)
                s = sum(1 for u in component if u in boundary[k])
                total += s * (s - 1) // 2
            counts.append(total)

        skew = abs(counts[0] - counts[1])
        if best is None or skew < best:
            best = skew

    return -1 if best is None else best

def gen_small(rng):
    tuples = [
        (1, [-1], [], 0),
        (1, [-1], [], 100),
        (2, [-1, 0], [5], 0),
        (2, [-1, 0], [5], 5),
        (2, [-1, 0], [5], 10),
        (3, [-1, 0, 1], [5, 7], 2),
        (3, [-1, 0, 1], [5, 7], 1),
        (3, [-1, 0, 1], [5, 5], 0),
        (3, [-1, 0, 0], [4, 4], 0),
        (4, [-1, 0, 1, 2], [1, 1, 1], 1),
        (4, [-1, 0, 0, 0], [3, 4, 5], 2),
        (4, [-1, 0, 1, 1], [2, 3, 4], 1),
        (5, [-1, 0, 1, 2, 3], [1, 2, 3, 4], 3),
        (5, [-1, 0, 0, 0, 0], [1, 2, 3, 4], 2),
        (5, [-1, 0, 1, 1, 2], [2, 2, 3, 4], 3),
        (6, [-1, 0, 1, 2, 3, 4], [1, 1, 1, 1, 1], 2),
        (6, [-1, 0, 0, 1, 1, 2], [2, 2, 3, 3, 4], 4),
        (6, [-1, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1], 0),
    ]
    for _ in range(30):
        n = rng.randint(1, 6)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        weights = [rng.randint(1, 5) for _ in range(n - 1)]
        target_bound = rng.randint(0, 10)
        tuples.append((n, parent, weights, target_bound))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        weights = [rng.randint(1, 100) for _ in range(n - 1)]
        target_bound = sum(weights)
        out.append((n, parent, weights, target_bound))
    return out
