SPEC = '''
tree_prefix_xor_rank_under_rotation(n, parent, labels, ops, queries)

Rooted tree: node 0 is the root. parent[i] is the parent of node i; parent[0] == -1 and 0 <= parent[i] < i for i > 0.
Each node has an xor label labels[i], an integer in [0, 10^9].

Children of a node are initially ordered by increasing node index. An operation is a tuple
    ("rotate", v, c, new_label)
meaning: rotate the current child list of v left by one position, then relabel the child now at 0-based position c to new_label.
The child list length does not change, so 0 <= c < len(children(v)) must hold.

A query is a tuple (v, t). It asks: how many nodes u in the subtree of v, including v, have current label labels[u] <= t?

Return a list of integers, one answer per query, in query order.

Limits: n <= 150000, len(ops) <= 150000, len(queries) <= 150000, labels and t are integers in [0, 10^9].
The solution must handle the largest inputs in about one second.

Example:
    n = 3
    parent = [-1, 0, 0]
    labels = [5, 1, 9]
    ops = [("rotate", 0, 0, 7)]
    queries = [(0, 10), (1, 10), (2, 8)]
    returns [3, 1, 1]
    because children of 0 rotate from [1, 2] to [2, 1], node 2 is relabeled to 7, and the counts are 3, 1, and 1.
'''

ENTRY = "tree_prefix_xor_rank_under_rotation"


def brute(n, parent, labels, ops, queries):
    parent = list(parent)
    labels = list(labels)
    children = [[] for _ in range(n)]
    for i in range(n):
        p = parent[i]
        if p >= 0:
            children[p].append(i)

    for op in ops:
        _, v, c, new_label = op
        ch = children[v]
        ch = ch[1:] + ch[:1]
        children[v] = ch
        labels[ch[c]] = new_label

    answers = []
    for v, t in queries:
        stack = [v]
        count = 0
        while stack:
            u = stack.pop()
            if labels[u] <= t:
                count += 1
            stack.extend(children[u])
        answers.append(count)
    return answers


def gen_small(rng):
    cases = [
        (0, [], [], [], []),
        (1, [-1], [0], [], [(0, 0), (0, -1)]),
        (1, [-1], [10 ** 9], [], [(0, 10 ** 9), (0, 10 ** 9 - 1)]),
        (2, [-1, 0], [5, 5], [], [(0, 5), (0, 4)]),
        (3, [-1, 0, 0], [5, 1, 9], [("rotate", 0, 0, 7)], [(0, 10), (1, 10), (2, 8)]),
        (4, [-1, 0, 1, 1], [2, 8, 3, 9], [("rotate", 1, 0, 4)], [(1, 5), (1, 10)]),
        (4, [-1, 0, 0, 2], [7, 7, 7, 7], [("rotate", 0, 1, 0)], [(0, 7), (0, 6)]),
        (5, [-1, 0, 0, 1, 1], [1, 2, 3, 4, 5], [("rotate", 1, 0, 9), ("rotate", 0, 1, 0)], [(1, 9), (0, 9)]),
        (6, [-1, 0, 1, 2, 3, 4], [9, 8, 7, 6, 5, 4], [("rotate", 0, 0, 1)], [(0, 9), (5, 4)]),
        (7, [-1, 0, 0, 0, 0, 0, 0], [0, 10 ** 9, 10 ** 9, 10 ** 9, 10 ** 9, 10 ** 9, 10 ** 9], [("rotate", 0, 3, 5)], [(0, 5), (0, 4)]),
    ]

    while len(cases) < 25:
        n = rng.randint(1, 7)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        labels = [rng.randint(0, 20) for _ in range(n)]

        children = [[] for _ in range(n)]
        for i in range(n):
            p = parent[i]
            if p >= 0:
                children[p].append(i)

        ops = []
        for _ in range(rng.randint(0, 4)):
            internal = [v for v in range(n) if children[v]]
            if not internal:
                break
            v = rng.choice(internal)
            c = rng.randint(0, len(children[v]) - 1)
            ops.append(("rotate", v, c, rng.randint(0, 20)))
            ch = children[v]
            children[v] = ch[1:] + ch[:1]

        queries = [(rng.randint(0, n - 1), rng.randint(0, 20)) for _ in range(rng.randint(0, 4))]
        cases.append((n, parent, labels, ops, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        labels = [rng.randint(0, 10 ** 9) for _ in range(n)]

        children = [[] for _ in range(n)]
        for i in range(n):
            p = parent[i]
            if p >= 0:
                children[p].append(i)

        internal = [v for v in range(n) if children[v]]
        ops = []
        for _ in range(150000):
            v = rng.choice(internal)
            c = rng.randint(0, len(children[v]) - 1)
            ops.append(("rotate", v, c, rng.randint(0, 10 ** 9)))
            ch = children[v]
            children[v] = ch[1:] + ch[:1]

        queries = [(rng.randint(0, n - 1), rng.randint(0, 10 ** 9)) for _ in range(150000)]
        cases.append((n, parent, labels, ops, queries))
    return cases
