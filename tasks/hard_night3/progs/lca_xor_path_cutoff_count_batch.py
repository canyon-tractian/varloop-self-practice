SPEC = '''
lca_xor_path_cutoff_count_batch(n, parent, labels, queries)

Given a rooted tree with nodes 0..n-1 and root 0. parent[0] = -1 and parent[i] < i for i > 0. labels[i] is an integer. Define xor_label[0] = labels[0], and for i > 0, xor_label[i] = labels[i] ^ labels[parent[i]].

Each query is (u, v, cutoff). Let c be the lowest common ancestor of u and v. Count nodes x on the path from u to v, inclusive, such that xor_label[x] >= cutoff. Return a list of integers, one per query, in the same order as queries.

Limits: 1 <= n <= 100000, 0 <= len(queries) <= 100000, and labels and cutoff are integers in [0, 2^20 - 1]. The solution must handle the largest sizes in about a second.

Worked example: n = 3, parent = [-1, 0, 1], labels = [1, 2, 4], queries = [(0, 2, 3), (1, 2, 6)]. xor_label = [1, 3, 6]. For (0, 2, 3), the path is nodes 0, 1, 2 and nodes 1 and 2 pass the cutoff, so the answer is 2. For (1, 2, 6), the path is nodes 1, 2 and only node 2 passes the cutoff, so the answer is 1. Return [2, 1].
'''

ENTRY = "lca_xor_path_cutoff_count_batch"

def brute(n, parent, labels, queries):
    depth = [0] * n
    xor_label = [0] * n
    for i in range(1, n):
        depth[i] = depth[parent[i]] + 1
        xor_label[i] = labels[i] ^ labels[parent[i]]
    xor_label[0] = labels[0]

    def lca(u, v):
        if depth[u] < depth[v]:
            u, v = v, u
        diff = depth[u] - depth[v]
        while diff:
            u = parent[u]
            diff -= 1
        if u == v:
            return u
        pu, pv = u, v
        while pu != pv:
            pu = parent[pu]
            pv = parent[pv]
        return parent[pu]

    def path_nodes(u, v):
        c = lca(u, v)
        nodes = []
        x = u
        while x != c:
            nodes.append(x)
            x = parent[x]
        nodes.append(c)
        x = v
        while x != c:
            nodes.append(x)
            x = parent[x]
        return nodes

    answers = []
    for u, v, cutoff in queries:
        count = 0
        for x in path_nodes(u, v):
            if xor_label[x] >= cutoff:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        (1, [-1], [5], [(0, 0, 0)]),
        (1, [-1], [5], [(0, 0, 6)]),
        (2, [-1, 0], [3, 5], [(0, 1, 0)]),
        (2, [-1, 0], [3, 5], [(0, 1, 4)]),
        (3, [-1, 0, 1], [1, 2, 4], [(0, 2, 3)]),
        (3, [-1, 0, 1], [1, 2, 3], []),
        (4, [-1, 0, 1, 1], [7, 8, 9, 10], [(2, 2, 0)]),
        (2, [-1, 0], [5, 5], [(0, 1, 0)]),
        (2, [-1, 0], [5, 7], [(0, 1, 2)]),
        (2, [-1, 0], [1, 2], [(0, 1, 4)]),
        (3, [-1, 0, 1], [9, 1, 2], [(0, 2, 0)]),
        (5, [-1, 0, 1, 2, 2], [0, 1, 2, 3, 4], [(0, 4, 0), (2, 4, 1)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        labels = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            cutoff = rng.randint(0, 7)
            queries.append((u, v, cutoff))
        cases.append((n, parent, labels, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        labels = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        queries = []
        for _ in range(100000):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            cutoff = rng.randint(0, (1 << 20) - 1)
            queries.append((u, v, cutoff))
        cases.append((n, parent, labels, queries))
    return cases
