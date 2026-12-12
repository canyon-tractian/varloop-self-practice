import random

SPEC = '''
tree_depth_xor_second_order_query(n, parent, values, queries)

You are given a rooted tree on n nodes. Node 0 is the root. parent[0] == -1, and parent[i] is the parent of node i for i >= 1. The tree is valid: following parent pointers from every node reaches node 0.

Depths are 0-based: depth(0) == 0 and depth(v) == depth(parent[v]) + 1.

For each node v, define root_xor(v) as the xor of values along the path from the root to v:
    root_xor(0) == values[0]
    root_xor(v) == values[v] xor root_xor(parent[v])

For each depth d, define depth_xor[d] as the xor of root_xor(v) over all nodes v whose depth equals d.

Each query is a pair [lo, hi] of nonnegative integers with lo <= hi. A depth d matches the query iff lo <= depth_xor[d] <= hi.

Return a list with one answer per query. For each query, return the second-smallest depth d that matches the query, or -1 if fewer than two depths match.

Input limits: n up to 100000, queries up to 50000, values and query bounds are nonnegative integers up to 2^32 - 1. The solution must handle the largest inputs in about one second.

Worked example:
    n = 3
    parent = [-1, 0, 1]
    values = [1, 2, 4]
    queries = [[0, 10], [5, 10]]
    root_xor = [1, 3, 7]
    depth_xor = [1, 3, 7]
    For [0, 10], matching depths are 0, 1, 2, so the answer is 1.
    For [5, 10], matching depths are 2 only, so the answer is -1.
    Return [1, -1].
'''

ENTRY = "tree_depth_xor_second_order_query"

def brute(n, parent, values, queries):
    if n == 0:
        return [-1 for _ in queries]

    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    depth = [0] * n
    root_xor = [0] * n
    stack = [0]
    root_xor[0] = values[0]
    while stack:
        v = stack.pop()
        for c in children[v]:
            depth[c] = depth[v] + 1
            root_xor[c] = values[c] ^ root_xor[v]
            stack.append(c)

    max_depth = max(depth)
    depth_xor = [0] * (max_depth + 1)
    for v in range(n):
        depth_xor[depth[v]] ^= root_xor[v]

    answers = []
    for query in queries:
        lo, hi = query
        matches = [d for d in range(max_depth + 1) if lo <= depth_xor[d] <= hi]
        if len(matches) >= 2:
            answers.append(matches[1])
        else:
            answers.append(-1)
    return answers

def gen_small(rng):
    cases = [
        (0, [], [], [[0, 10]]),
        (1, [-1], [7], [[0, 10]]),
        (1, [-1], [7], [[8, 10]]),
        (3, [-1, 0, 1], [1, 2, 4], [[0, 10], [5, 10]]),
        (2, [-1, 0], [5, 5], [[0, 10]]),
        (2, [-1, 0], [0, 0], [[0, 0]]),
        (4, [-1, 0, 0, 1], [3, 1, 2, 4], [[0, 15]]),
        (4, [-1, 0, 1, 2], [0, 0, 0, 0], [[0, 0]]),
        (5, [-1, 0, 0, 0, 0], [2**32 - 1, 0, 0, 0, 0], [[0, 2**32 - 1]]),
        (5, [-1, 0, 1, 2, 3], [2**32 - 1, 2**32 - 1, 2**32 - 1, 2**32 - 1], [[0, 2**32 - 1]]),
    ]

    while len(cases) < 25:
        n = rng.randint(1, 6)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randint(0, i - 1))
        values = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 3)):
            lo = rng.randint(0, 15)
            hi = rng.randint(lo, 15)
            queries.append([lo, hi])
        cases.append((n, parent, values, queries))

    return cases

def gen_large(rng):
    def path_case(n, q):
        parent = [-1] + list(range(n - 1))
        values = [rng.randint(0, 2**32 - 1) for _ in range(n)]
        queries = []
        for _ in range(q):
            lo = rng.randint(0, 2**32 - 1)
            hi = rng.randint(lo, 2**32 - 1)
            queries.append([lo, hi])
        return (n, parent, values, queries)

    return [
        path_case(100000, 50000),
        path_case(100000, 50000),
        path_case(100000, 50000),
    ]
