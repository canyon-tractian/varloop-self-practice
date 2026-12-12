SPEC = '''tree_path_rank_batch_query(n, parent, weights, queries)

You are given a rooted tree with vertices 0..n-1. parent[0] is -1, and for i > 0, parent[i] is the parent of i. The root is 0. depth[0] = 0 and depth[i] = depth[parent[i]] + 1.

weights[i] is the integer weight of vertex i. The path sum between a and b is the sum of weights on the unique path from a to b, inclusive of both endpoints.

Each query is a tuple (s, k, D). Let d0 = depth[s]. The candidate set is
C = { j : depth[j] <= D and abs(depth[j] - d0) <= k }.
For j in C, let p_j = path_sum(s, j). Define the ascending rank of j as
rank(j) = 1 + |{ i in C : p_i < p_j }|.
Ties in path sum receive the same rank.

Return a list with one result per query, in query order. Each result is a list of [j, rank] pairs for j in C, sorted by j ascending. If C is empty, return [].

Input size limits: n <= 30000, len(queries) <= 5000, 0 <= k <= 2, 0 <= D <= n, -1000 <= weights[i] <= 1000. A correct solution must handle the largest inputs in about one second.

Worked example:
n = 4
parent = [-1, 0, 1, 1]
weights = [1, 2, 3, 4]
queries = [(1, 1, 2)]
depths are [0, 1, 2, 2]. For s = 1, d0 = 1, so C = {0, 1, 2, 3}.
path sums from 1 are: to 0 = 3, to 1 = 2, to 2 = 5, to 3 = 6.
Ranks are: j=1 -> 1, j=0 -> 2, j=2 -> 3, j=3 -> 4.
Return: [[0, 2], [1, 1], [2, 3], [3, 4]]
'''

ENTRY = "tree_path_rank_batch_query"


def brute(n, parent, weights, queries):
    depth = [0] * n
    for i in range(n):
        if i != 0:
            depth[i] = depth[parent[i]] + 1

    def lca(a, b):
        while depth[a] > depth[b]:
            a = parent[a]
        while depth[b] > depth[a]:
            b = parent[b]
        if a == b:
            return a
        while a != b:
            a = parent[a]
            b = parent[b]
        return a

    def path_sum(a, b):
        l = lca(a, b)
        total = 0
        x = a
        while True:
            total += weights[x]
            if x == l:
                break
            x = parent[x]
        x = b
        while True:
            if x != l:
                total += weights[x]
            if x == l:
                break
            x = parent[x]
        return total

    results = []
    for s, k, D in queries:
        d0 = depth[s]
        candidates = [j for j in range(n) if depth[j] <= D and abs(depth[j] - d0) <= k]
        p = {j: path_sum(s, j) for j in candidates}
        rows = []
        for j in sorted(candidates):
            rank = 1 + sum(1 for i in candidates if p[i] < p[j])
            rows.append([j, rank])
        results.append(rows)
    return results


def gen_small(rng):
    tuples = [
        (1, [-1], [5], [(0, 0, 0)]),
        (2, [-1, 0], [1, 2], [(1, 0, 0)]),
        (3, [-1, 0, 0], [1, 1, 1], [(0, 1, 1)]),
        (4, [-1, 0, 1, 1], [1, 2, 3, 4], [(1, 1, 2)]),
        (4, [-1, 0, 1, 1], [1, 2, 3, 4], [(1, 0, 1)]),
        (5, [-1, 0, 0, 1, 1], [1, 2, 3, 4, 5], [(2, 2, 2)]),
        (6, [-1, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6], [(5, 1, 5)]),
        (3, [-1, 0, 0], [5, 5, 5], [(0, 0, 0)]),
        (7, [-1, 0, 1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6, 7], [(3, 1, 2)]),
        (6, [-1, 0, 0, 0, 0, 0], [2, 2, 2, 2, 2, 2], [(5, 1, 1)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 7)
        parent = [-1] + [rng.randrange(i) for i in range(1, n)]
        weights = [rng.randint(-3, 3) for _ in range(n)]
        q = rng.randint(1, 4)
        queries = []
        for _ in range(q):
            s = rng.randrange(n)
            k = rng.randint(0, 2)
            D = rng.randint(0, n)
            queries.append((s, k, D))
        tuples.append((n, parent, weights, queries))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 30000
        parent = [-1] + list(range(n - 1))
        weights = [rng.randint(-1000, 1000) for _ in range(n)]
        queries = []
        for _ in range(5000):
            s = rng.randrange(n)
            k = rng.randint(0, 2)
            D = s
            queries.append((s, k, D))
        tuples.append((n, parent, weights, queries))
    return tuples
