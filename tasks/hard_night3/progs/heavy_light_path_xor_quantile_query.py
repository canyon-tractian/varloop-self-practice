SPEC = '''
heavy_light_path_xor_quantile_query(n, parent, labels, queries)

Given a rooted tree with nodes numbered 1..n and root 1, each node i has an xor label labels[i].
parent[1] is 0, and parent[i] is the parent of i for i > 1. Following parent pointers from any node reaches 1.
For every node i, define path_xor(i) as the xor of labels[j] for j on the path from 1 to i, including both endpoints.
For a query (v, k), consider all nodes u in the subtree of v, including v, and return the kth smallest path_xor(u) among those nodes, using 1-based k. If k is outside 1..size(subtree(v)), return -1. Otherwise return the kth smallest value.
Return a list of integers, one answer per query, in query order.

Input limits: 1 <= n <= 200000, 1 <= len(queries) <= 200000, 0 <= labels[i] < 2^30, 1 <= v <= n, and k is a positive integer. The solution must handle the largest inputs in about a second.

Worked example:
n = 3
parent = [0, 1, 1]
labels = [0, 1, 2]
queries = [(1, 1), (1, 2), (1, 3), (2, 1), (3, 1)]
path_xor(1) = 1, path_xor(2) = 1 xor 1 = 0, path_xor(3) = 1 xor 2 = 3.
For v = 1 the values are [1, 0, 3], sorted [0, 1, 3], so answers are 0, 1, 3.
For v = 2 the only value is 0, so the answer is 0.
For v = 3 the only value is 3, so the answer is 3.
Return [0, 1, 3, 0, 3].
'''

ENTRY = "heavy_light_path_xor_quantile_query"

def brute(n, parent, labels, queries):
    children = [[] for _ in range(n + 1)]
    for i in range(2, n + 1):
        children[parent[i]].append(i)

    path = [0] * (n + 1)
    stack = [(1, labels[1])]
    while stack:
        u, px = stack.pop()
        path[u] = px
        for v in children[u]:
            stack.append((v, px ^ labels[v]))

    answers = []
    for v, k in queries:
        if v < 1 or v > n or k < 1:
            answers.append(-1)
            continue
        vals = []
        stack = [v]
        while stack:
            u = stack.pop()
            vals.append(path[u])
            stack.extend(children[u])
        if k > len(vals):
            answers.append(-1)
        else:
            vals.sort()
            answers.append(vals[k - 1])
    return answers

def gen_small(rng):
    tuples = [
        (1, [0, 0], [0, 0], [(1, 1)]),
        (1, [0, 0], [0, 1073741823], [(1, 1)]),
        (1, [0, 0], [0, 5], [(1, 2)]),
        (2, [0, 1, 1], [0, 5, 5], [(1, 1), (1, 2), (2, 1), (2, 2)]),
        (3, [0, 1, 1], [0, 7, 7, 7], [(1, 1), (1, 2), (1, 3), (1, 4), (2, 1)]),
        (3, [0, 1, 2], [0, 1, 2, 4], [(1, 1), (1, 2), (1, 3), (3, 1), (2, 1)]),
        (4, [0, 1, 1, 2], [0, 3, 3, 3, 3], [(1, 1), (1, 2), (1, 3), (1, 4), (4, 1), (2, 1)]),
        (5, [0, 1, 2, 3, 4], [0, 1, 2, 4, 8, 16], [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (5, 1)]),
        (4, [0, 1, 2, 3], [0, 0, 0, 0, 0], [(1, 1), (1, 2), (1, 3), (1, 4)]),
        (6, [0, 1, 2, 3, 4, 5], [0, 1, 1, 1, 1, 1, 1], [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6)]),
        (3, [0, 1, 2], [0, 9, 9, 9], [(2, 1), (2, 2), (3, 1), (3, 2)]),
        (2, [0, 1, 1], [0, 0, 0], [(1, 1), (1, 2)]),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 7)
        parent = [0] * (n + 1)
        labels = [0] * (n + 1)
        for i in range(2, n + 1):
            parent[i] = rng.randint(1, i - 1)
        for i in range(1, n + 1):
            labels[i] = rng.randint(0, 7)
        queries = []
        for _ in range(rng.randint(1, 4)):
            v = rng.randint(1, n)
            k = rng.randint(1, n + 1)
            queries.append((v, k))
        tuples.append((n, parent, labels, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        parent = [0] * (n + 1)
        labels = [0] * (n + 1)
        for i in range(2, n + 1):
            parent[i] = rng.randint(1, i - 1)
        for i in range(1, n + 1):
            labels[i] = rng.randint(0, (1 << 30) - 1)

        children = [[] for _ in range(n + 1)]
        for i in range(2, n + 1):
            children[parent[i]].append(i)

        size = [1] * (n + 1)
        order = []
        stack = [1]
        while stack:
            u = stack.pop()
            order.append(u)
            stack.extend(children[u])
        for u in reversed(order):
            for v in children[u]:
                size[u] += size[v]

        queries = []
        for _ in range(200000):
            v = rng.randint(1, n)
            k = rng.randint(1, size[v])
            queries.append((v, k))

        tuples.append((n, parent, labels, queries))
    return tuples
