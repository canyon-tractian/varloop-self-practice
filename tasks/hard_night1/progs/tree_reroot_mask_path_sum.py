import random

SPEC = '''
tree_reroot_mask_path_sum(n, edges, edge_colors, mask, parity)

Inputs:
- n: number of vertices, 1 <= n <= 5000. Vertices are 0..n-1.
- edges: list of [u, v, w], length n-1, describing a connected tree. u and v are valid vertex indices. w is an integer edge weight, -1000 <= w <= 1000.
- edge_colors: list of length len(edges); edge_colors[i] is the color of edges[i], an integer in 0..3.
- mask: integer in 0..65535. For colors a and b in 0..3, bit (a*4 + b) of mask is 1 exactly when transition a -> b is allowed.
- parity: 0 or 1. 0 means even path length, 1 means odd path length.

For a fixed root r, consider every nonempty path from r to another vertex. The first edge of the path is always allowed. For each later edge, if the previous edge color is a and the current edge color is b, the transition a -> b is allowed iff bit (a*4 + b) of mask is 1. A path is valid iff all of its transitions are allowed.

Among valid paths from r, choose the path with maximum total edge weight. Ties are broken by smaller number of edges; if two paths still tie in weight and length, they have the same parity. Return the sorted list of roots r for which the chosen path's number of edges has parity equal to parity. If no valid nonempty path exists from r, r is not returned.

Return value: list of integers, sorted ascending.

Limits: n up to 5000, edge weights up to absolute value 1000, colors 0..3, mask 0..65535, parity 0/1. A correct solution must handle the largest inputs in about one second.

Worked example:
tree_reroot_mask_path_sum(3, [[0, 1, 5], [1, 2, 7]], [0, 1], 2, 0)
returns [0].
Explanation: mask 2 has bit 1 set, so transition 0 -> 1 is allowed. From root 0, the best valid path is 0-1-2 with weight 12 and length 2, which has even parity, so 0 is returned. From root 1, the best valid path has length 1, odd parity. From root 2, the path 2-1-0 would need transition 1 -> 0, which is not allowed.
'''

ENTRY = "tree_reroot_mask_path_sum"


def brute(n, edges, edge_colors, mask, parity):
    adj = [[] for _ in range(n)]
    for i, (u, v, w) in enumerate(edges):
        c = edge_colors[i]
        adj[u].append((v, w, c))
        adj[v].append((u, w, c))

    answers = []
    for r in range(n):
        best_weight = None
        best_length = None

        def dfs(u, parent, weight_sum, length, previous_color):
            nonlocal best_weight, best_length
            if u != r:
                if (
                    best_weight is None
                    or weight_sum > best_weight
                    or (weight_sum == best_weight and length < best_length)
                ):
                    best_weight = weight_sum
                    best_length = length
            for v, w, c in adj[u]:
                if v == parent:
                    continue
                if previous_color is not None:
                    if not ((mask >> (previous_color * 4 + c)) & 1):
                        continue
                dfs(v, u, weight_sum + w, length + 1, c)

        dfs(r, -1, 0, 0, None)
        if best_weight is not None and best_length % 2 == parity:
            answers.append(r)
    return answers


def gen_small(rng):
    tuples = [
        (1, [], [], 0, 0),
        (1, [], [], 65535, 1),
        (2, [[0, 1, 0]], [3], 0, 0),
        (2, [[0, 1, 0]], [3], 0, 1),
        (2, [[0, 1, -10]], [0], 65535, 1),
        (2, [[0, 1, 10]], [3], 0, 0),
        (3, [[0, 1, 1], [1, 2, 1]], [0, 1], 2, 0),
        (3, [[0, 1, 1], [1, 2, 1]], [0, 1], 0, 0),
        (3, [[0, 1, 1], [1, 2, 1]], [0, 1], 2, 1),
        (3, [[0, 1, 5], [1, 2, -5]], [2, 2], 0, 1),
        (3, [[0, 1, 5], [1, 2, -5]], [2, 2], 1024, 0),
        (4, [[0, 1, 1], [1, 2, 1], [2, 3, 1]], [0, 1, 2], 66, 0),
        (4, [[0, 1, 1], [0, 2, 2], [0, 3, 3]], [0, 1, 2], 0, 1),
        (4, [[0, 1, 1], [0, 2, 2], [0, 3, 3]], [0, 1, 2], 65535, 0),
        (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], [0, 1, 2, 3], 0, 0),
        (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], [0, 1, 2, 3], 0, 1),
        (5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], [0, 1, 2, 3], 65535, 0),
        (6, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2]], [1, 1, 1, 1, 1], 0, 1),
        (6, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2]], [1, 1, 1, 1, 1], 0, 0),
        (6, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2]], [1, 1, 1, 1, 1], 0b0000000000000001, 1),
    ]

    def make_tree(n):
        edges = []
        colors = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i, rng.randint(-20, 20)])
            colors.append(rng.randrange(4))
        return edges, colors

    for _ in range(20):
        n = rng.randint(1, 6)
        edges, colors = make_tree(n)
        tuples.append((n, edges, colors, rng.randrange(0, 65536), rng.randrange(2)))
    return tuples


def gen_large(rng):
    def make_tree(n):
        edges = []
        colors = []
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append([p, i, rng.randint(-100, 100)])
            colors.append(rng.randrange(4))
        return edges, colors

    result = []
    for _ in range(3):
        n = 5000
        edges, colors = make_tree(n)
        result.append((n, edges, colors, rng.randrange(0, 65536), rng.randrange(2)))
    return result
