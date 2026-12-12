import itertools

SPEC = '''
prefix_depth_vertex_cut_min_polynomial_matrix_count(n, parent, weights, queries)

You are given a rooted weighted tree with vertices 0..n-1. parent[0] is -1, parent[i] < i for i > 0, and weights[0] is 0. weights[i] is the positive integer weight of the edge between parent[i] and i.

A vertex cut is a set C of vertices removed from the tree. After the cut, define the cut depth of a vertex v as follows:
- if v is in C, its cut depth is undefined;
- otherwise, if v == 0, its cut depth is 0;
- otherwise, if parent[v] is in C, its cut depth is 0;
- otherwise, its cut depth is cut_depth(parent[v]) + weights[v].

A query pair (a, b) is satisfied exactly when a and b are both not in C and cut_depth(a) == cut_depth(b).

Choose a minimum-size vertex cut C such that every query pair is satisfied. Return the minimum possible size of C. If no vertex cut can satisfy all query pairs, return -1.

Input size limits: 1 <= n <= 1500, 0 <= len(queries) <= 300, weights are positive integers at most 100, and parent[i] < i. The solution must handle the largest allowed inputs in about one second.

Worked example:
prefix_depth_vertex_cut_min_polynomial_matrix_count(3, [-1, 0, 1], [0, 2, 4], [[0, 2]])
returns 1, because cutting vertex 1 makes cut_depth(0) == 0 and cut_depth(2) == 0.
'''

ENTRY = "prefix_depth_vertex_cut_min_polynomial_matrix_count"

def brute(n, parent, weights, queries):
    def cut_depths(cut):
        cutset = set(cut)
        depth = [None] * n
        for v in range(n):
            if v in cutset:
                depth[v] = None
            elif v == 0:
                depth[v] = 0
            elif parent[v] in cutset:
                depth[v] = 0
            else:
                depth[v] = depth[parent[v]] + weights[v]
        return depth

    for size in range(0, n + 1):
        for cut in itertools.combinations(range(n), size):
            depth = cut_depths(cut)
            ok = True
            for a, b in queries:
                if depth[a] is None or depth[b] is None or depth[a] != depth[b]:
                    ok = False
                    break
            if ok:
                return size
    return -1

def gen_small(rng):
    return [
        (1, [-1], [0], []),
        (1, [-1], [0], [[0, 0]]),
        (2, [-1, 0], [0, 5], [[0, 1]]),
        (2, [-1, 0], [0, 5], [[1, 1]]),
        (3, [-1, 0, 1], [0, 2, 4], [[0, 2]]),
        (3, [-1, 0, 1], [0, 2, 4], [[0, 1]]),
        (3, [-1, 0, 1], [0, 2, 4], [[1, 2]]),
        (3, [-1, 0, 1], [0, 2, 4], [[0, 2], [1, 1]]),
        (4, [-1, 0, 0, 1], [0, 1, 2, 3], [[1, 2]]),
        (4, [-1, 0, 0, 1], [0, 1, 2, 3], [[1, 3]]),
        (4, [-1, 0, 0, 1], [0, 1, 2, 3], [[2, 3]]),
        (4, [-1, 0, 0, 1], [0, 1, 2, 3], [[1, 2], [3, 3]]),
        (4, [-1, 0, 0, 1], [0, 1, 2, 3], [[1, 2], [3, 2]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 2, 3, 4], [[1, 2]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 2, 3, 4], [[3, 4]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 2, 3, 4], [[1, 3]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 2, 3, 4], [[1, 4]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 2, 3, 4], [[3, 4], [1, 2]]),
        (4, [-1, 0, 0], [0, 2, 2], [[1, 2]]),
        (4, [-1, 0, 0], [0, 2, 2], [[1, 2], [1, 1]]),
        (4, [-1, 0, 0], [0, 1, 2], [[1, 2]]),
        (4, [-1, 0, 0], [0, 1, 2], [[1, 2], [2, 1]]),
        (4, [-1, 0, 0], [0, 1, 2], [[1, 2], [1, 1], [2, 2]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 1, 1, 1], [[1, 2], [3, 4]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 1, 1, 1], [[1, 3]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 1, 1, 1], [[3, 4], [1, 3]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 1, 1, 1], [[3, 4], [1, 2]]),
        (6, [-1, 0, 1, 2, 3, 4], [0, 1, 1, 1, 1, 1], [[0, 5]]),
        (6, [-1, 0, 1, 2, 3, 4], [0, 1, 1, 1, 1, 1], [[0, 4]]),
        (6, [-1, 0, 1, 2, 3, 4], [0, 1, 1, 1, 1, 1], [[0, 5], [1, 5]]),
        (5, [-1, 0, 0, 1, 2], [0, 1, 1, 1, 1], [[1, 2], [3, 4], [3, 4]]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        weights = [0] + [rng.randint(1, 20) for _ in range(n - 1)]
        queries = []
        for _ in range(250):
            queries.append([rng.randrange(n), rng.randrange(n)])
        cases.append((n, parent, weights, queries))
    return cases
