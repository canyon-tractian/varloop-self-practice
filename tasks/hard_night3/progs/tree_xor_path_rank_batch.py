SPEC = '''
tree_xor_path_rank_batch(n, parent, values, queries)

You are given a rooted tree with n nodes numbered 0 through n-1. Node 0 is the root.
parent is a list of length n: parent[0] is -1, and for i > 0, 0 <= parent[i] < i.
values is a list of length n of nonnegative integers.

Define path_xor(i) as the XOR of values[j] for every node j on the path from node 0 to node i, inclusive.
For a node v, define subtree(v) as the set of nodes u such that the path from node 0 to u passes through v.
For a query (v, k), return the kth smallest path_xor(u) over all u in subtree(v), with k starting at 1.
Return a list of integers containing the answers in the same order as queries.

Limits: 1 <= n <= 8000, 0 <= len(queries) <= 8000, 0 <= values[i] <= 10**9, and 1 <= k <= |subtree(v)|.
The solution must handle the largest sizes in about a second.

Worked example:
n = 4
parent = [-1, 0, 0, 1]
values = [1, 2, 3, 4]
path_xor = [1, 3, 2, 7]
queries = [(0, 1), (1, 2), (2, 1)]
subtree(0) = {0, 1, 2, 3}, subtree(1) = {1, 3}, subtree(2) = {2}
Answers: kth smallest of [1, 3, 2, 7] is 1; kth smallest of [3, 7] is 7; kth smallest of [2] is 2.
Return [1, 7, 2].
'''

ENTRY = "tree_xor_path_rank_batch"


def brute(n, parent, values, queries):
    path_xor = [0] * n
    for i in range(n):
        if parent[i] == -1:
            path_xor[i] = values[i]
        else:
            path_xor[i] = values[i] ^ path_xor[parent[i]]

    answers = []
    for v, k in queries:
        vals = []
        for u in range(n):
            x = u
            found = False
            while x != -1:
                if x == v:
                    found = True
                    break
                x = parent[x]
            if found:
                vals.append(path_xor[u])
        vals.sort()
        answers.append(vals[k - 1])
    return answers


def gen_small(rng):
    cases = [
        (1, [-1], [0], [(0, 1)]),
        (1, [-1], [10 ** 9], [(0, 1)]),
        (2, [-1, 0], [5, 5], [(0, 1), (0, 2), (1, 1)]),
        (3, [-1, 0, 0], [7, 7, 7], [(0, 1), (0, 2), (0, 3)]),
        (4, [-1, 0, 0, 1], [1, 2, 3, 4], [(0, 1), (1, 2), (2, 1)]),
        (3, [-1, 0, 0], [1, 2, 3], []),
        (4, [-1, 0, 1, 1], [3, 3, 3, 3], [(0, 1), (0, 2), (0, 3), (0, 4)]),
        (2, [-1, 0], [0, 10 ** 9], [(0, 1), (0, 2)]),
        (3, [-1, 0, 0], [9, 9, 9], [(0, 3)]),
        (5, [-1, 0, 0, 1, 1], [1, 2, 3, 4, 5], [(0, 3), (1, 1), (3, 1), (4, 1)]),
        (5, [-1, 0, 1, 2, 2], [8, 8, 8, 8, 8], [(0, 5), (2, 2), (3, 1), (4, 1)]),
        (6, [-1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0], [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6)]),
    ]

    for _ in range(20):
        n = rng.randint(1, 7)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        values = [rng.randint(0, 20) for _ in range(n)]

        size = [1] * n
        for i in reversed(range(n)):
            par = parent[i]
            if par >= 0:
                size[par] += size[i]

        queries = []
        for _ in range(rng.randint(0, 5)):
            v = rng.randrange(n)
            k = rng.randint(1, size[v])
            queries.append((v, k))
        cases.append((n, parent, values, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 8000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randint(0, i - 1)
        values = [rng.randint(0, 10 ** 9) for _ in range(n)]

        size = [1] * n
        for i in reversed(range(n)):
            par = parent[i]
            if par >= 0:
                size[par] += size[i]

        queries = []
        for _ in range(8000):
            v = rng.randrange(n)
            k = rng.randint(1, size[v])
            queries.append((v, k))
        cases.append((n, parent, values, queries))
    return cases
