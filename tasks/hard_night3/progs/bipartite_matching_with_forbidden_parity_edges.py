import random
import itertools

SPEC = '''
bipartite_matching_with_forbidden_parity_edges(left_count, right_count, edges, forbidden_parity, q, k)

You are given a bipartite graph with left vertices 0..left_count-1 and right vertices 0..right_count-1.
edges is a list of triples (u, v, parity), where 0 <= u < left_count, 0 <= v < right_count, parity is 0 or 1, and no (u, v) pair appears more than once.
forbidden_parity is 0 or 1. An edge is a forbidden-parity edge when its parity equals forbidden_parity.
q is a nonnegative integer: the matching must use at least q forbidden-parity edges.
k is a nonnegative integer: the requested minimum matching size.

A matching is a set of edges with no shared left vertex and no shared right vertex.

Return a tuple (size, chosen_edges), where chosen_edges is the sorted list of (u, v) pairs in the matching.
If k == 0, return a maximum-size matching satisfying the q lower bound.
If k > 0, return a maximum-size matching satisfying the q lower bound and having size at least k.
If no matching satisfies the q lower bound and, when k > 0, size at least k, return (0, []).
Among all matchings with the returned size, choose the one whose sorted list of (u, v) pairs is lexicographically smallest.

Input limits: 0 <= left_count, right_count <= 200; 0 <= len(edges) <= 20000; 0 <= q <= min(left_count, right_count); 0 <= k <= min(left_count, right_count).
The solution must handle the largest inputs in about one second.

Worked example:
bipartite_matching_with_forbidden_parity_edges(2, 2, [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)], 1, 1, 2)
returns (2, [(0, 0), (1, 1)])
'''

ENTRY = "bipartite_matching_with_forbidden_parity_edges"


def brute(left_count, right_count, edges, forbidden_parity, q, k):
    edge_list = list(edges)
    max_size = min(left_count, right_count)
    best = None

    for size in range(0, max_size + 1):
        for combo in itertools.combinations(edge_list, size):
            used_left = [False] * left_count
            used_right = [False] * right_count
            chosen = []
            forbidden_count = 0
            ok = True

            for u, v, parity in combo:
                if used_left[u] or used_right[v]:
                    ok = False
                    break
                used_left[u] = True
                used_right[v] = True
                chosen.append((u, v))
                if parity == forbidden_parity:
                    forbidden_count += 1

            if not ok or forbidden_count < q:
                continue
            if k > 0 and size < k:
                continue

            chosen.sort()
            candidate = (size, chosen)
            if best is None:
                best = candidate
            elif size > best[0] or (size == best[0] and chosen < best[1]):
                best = candidate

    if best is None:
        return (0, [])
    return (best[0], best[1])


def gen_small(rng):
    return [
        (0, 0, [], 0, 0, 0),
        (1, 1, [], 0, 0, 0),
        (1, 1, [(0, 0, 0)], 0, 0, 0),
        (1, 1, [(0, 0, 1)], 1, 1, 0),
        (1, 1, [(0, 0, 0)], 1, 1, 0),
        (2, 2, [(0, 0, 1), (1, 1, 1)], 1, 2, 0),
        (2, 2, [(0, 0, 1), (1, 1, 0)], 1, 2, 0),
        (2, 2, [(0, 0, 1), (1, 1, 0)], 1, 1, 0),
        (2, 2, [(0, 0, 0), (1, 1, 0)], 1, 1, 0),
        (2, 2, [(0, 0, 1), (0, 1, 1), (1, 0, 0), (1, 1, 0)], 1, 1, 2),
        (2, 2, [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 0)], 1, 1, 2),
        (3, 3, [(0, 0, 1), (1, 1, 1), (2, 2, 0)], 1, 2, 0),
        (3, 3, [(0, 0, 1), (1, 1, 1), (2, 2, 0)], 1, 3, 0),
        (3, 3, [(0, 0, 1), (1, 1, 1), (2, 2, 0)], 1, 2, 3),
        (3, 3, [(0, 0, 1), (1, 1, 1), (2, 2, 0)], 1, 3, 3),
        (2, 3, [(0, 0, 1), (1, 1, 1), (0, 2, 0)], 1, 2, 0),
        (3, 2, [(0, 0, 1), (1, 1, 1), (2, 0, 0)], 1, 2, 0),
        (2, 2, [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1)], 1, 2, 0),
        (2, 2, [(0, 0, 0), (0, 1, 0), (1, 0, 0), (1, 1, 0)], 0, 1, 0),
        (2, 2, [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 1)], 0, 1, 0),
        (1, 2, [(0, 0, 1), (0, 1, 1)], 1, 1, 1),
        (2, 1, [(0, 0, 1), (1, 0, 1)], 1, 1, 1),
        (2, 2, [(0, 0, 1), (1, 1, 1), (0, 1, 0), (1, 0, 0)], 1, 1, 2),
        (2, 2, [(0, 0, 1), (1, 1, 0), (0, 1, 0), (1, 0, 1)], 1, 1, 2),
        (3, 3, [(0, 0, 1), (1, 1, 0), (2, 2, 1), (0, 1, 0), (1, 2, 0), (2, 0, 0)], 1, 2, 0),
        (2, 2, [(0, 0, 1), (1, 1, 1), (0, 1, 1), (1, 0, 0)], 1, 2, 2),
    ]


def gen_large(rng):
    results = []
    for _ in range(3):
        n = 200
        q = 100
        k = n
        edges = []
        seen = set()

        for i in range(n):
            parity = 1 if i < q else 0
            edges.append((i, i, parity))
            seen.add((i, i))

        target_extra = 8000
        attempts = 0
        while len(edges) < n + target_extra and attempts < target_extra * 30:
            attempts += 1
            u = rng.randrange(n)
            v = rng.randrange(n)
            if (u, v) in seen:
                continue
            parity = rng.randrange(2)
            seen.add((u, v))
            edges.append((u, v, parity))

        results.append((n, n, edges, 1, q, k))
    return results
