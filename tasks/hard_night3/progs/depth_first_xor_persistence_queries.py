SPEC = '''
depth_first_xor_persistence_queries(n, parent, values, queries)

You are given a rooted tree with n nodes numbered 0..n-1. Node 0 is the root. parent[i] is the parent of node i, with parent[0] = -1. The tree is valid: parent[i] < i for every i > 0. values[i] is an integer in [0, 255].

Compute the depth-first preorder order of the tree: visit a node, then visit its children in increasing index order.

For a query (k, v), delete the first k nodes of that preorder order. If v itself is deleted, the answer is 0. Otherwise, return the XOR of values[x] over all nodes x in the subtree of v that are not deleted.

Return a list of integers, one answer per query, in the same order as queries.

Input limits: 1 <= n <= 200000, 0 <= k <= n, 0 <= v < n, 1 <= len(queries) <= 200000, 0 <= values[i] <= 255. The solution must handle the largest sizes in about a second.

Worked example:
n = 4
parent = [-1, 0, 1, 1]
values = [1, 2, 3, 4]
queries = [(2, 2)]

Preorder order is [0, 1, 2, 3]. Deleting the first 2 nodes deletes {0, 1}. Node 2 remains and its subtree is {2}. The XOR is values[2] = 3.

Return: [3]
'''

ENTRY = "depth_first_xor_persistence_queries"

def brute(n, parent, values, queries):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)
    for ch in children:
        ch.sort()

    order = []

    def preorder(u):
        order.append(u)
        for v in children[u]:
            preorder(v)

    preorder(0)

    def subtree(u):
        res = []

        def collect(x):
            res.append(x)
            for y in children[x]:
                collect(y)

        collect(u)
        return res

    answers = []
    for k, v in queries:
        deleted = set(order[:k])
        if v in deleted:
            answers.append(0)
            continue
        total = 0
        for x in subtree(v):
            if x not in deleted:
                total ^= values[x]
        answers.append(total)
    return answers

def gen_small(rng):
    cases = [
        (1, [-1], [0], [(0, 0)]),
        (1, [-1], [255], [(0, 0), (1, 0)]),
        (2, [-1, 0], [1, 2], [(0, 0), (0, 1), (1, 0), (1, 1), (2, 1)]),
        (2, [-1, 0], [255, 255], [(1, 0), (2, 1)]),
        (3, [-1, 0, 0], [1, 2, 4], [(0, 0), (0, 1), (0, 2), (1, 0), (2, 1), (3, 2)]),
        (3, [-1, 0, 1], [5, 6, 7], [(0, 0), (0, 2), (1, 0), (2, 1), (3, 2)]),
        (4, [-1, 0, 1, 1], [1, 2, 3, 4], [(0, 0), (0, 3), (1, 0), (2, 1), (3, 2), (4, 3)]),
        (4, [-1, 0, 2, 2], [9, 8, 7, 6], [(0, 0), (0, 3), (1, 0), (2, 2), (3, 2), (4, 3)]),
        (5, [-1, 0, 1, 2, 2], [1, 2, 3, 4, 5], [(0, 0), (0, 4), (1, 0), (2, 1), (3, 2), (4, 3), (5, 4)]),
        (5, [-1, 0, 1, 2, 3], [10, 20, 30, 40, 50], [(0, 0), (0, 4), (1, 0), (2, 1), (3, 2), (4, 3), (5, 4)]),
        (6, [-1, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6], [(0, 0), (0, 5), (1, 0), (2, 1), (3, 2), (4, 3), (5, 4), (6, 5)]),
        (6, [-1, 0, 1, 2, 3, 5], [7, 8, 9, 10, 11, 12], [(0, 0), (0, 5), (1, 0), (2, 1), (3, 2), (4, 3), (5, 4), (6, 5)]),
        (7, [-1, 0, 1, 2, 3, 4, 5], [1, 1, 1, 1, 1, 1, 1], [(0, 0), (0, 6), (3, 2), (7, 6)]),
        (7, [-1, 0, 1, 2, 3, 4, 5], [0, 0, 0, 0, 0, 0, 0], [(0, 0), (3, 3), (7, 6)]),
        (8, [-1, 0, 1, 2, 3, 4, 5, 6], [255, 0, 255, 0, 255, 0, 255, 0], [(0, 0), (4, 4), (8, 7)]),
        (8, [-1, 0, 1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7, 8], [(0, 0), (0, 7), (2, 2), (5, 5), (8, 7)]),
        (5, [-1, 0, 1, 2, 3], [1, 2, 3, 4, 5], [(0, 0), (0, 4), (1, 0), (2, 1), (3, 2), (4, 3), (5, 4)]),
        (6, [-1, 0, 1, 2, 3, 5], [5, 6, 7, 8, 9, 10], [(0, 0), (0, 5), (1, 0), (2, 1), (3, 2), (4, 3), (5, 4), (6, 5)]),
        (3, [-1, 0, 2], [9, 8, 7], [(0, 0), (0, 2), (1, 0), (2, 1), (3, 2)]),
        (4, [-1, 2, 0, 2], [1, 2, 3, 4], [(0, 0), (0, 3), (1, 0), (2, 2), (3, 2), (4, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 7)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        values = [rng.randint(0, 255) for _ in range(n)]
        queries = [(rng.randint(0, n), rng.randrange(n)) for _ in range(rng.randint(1, 4))]
        cases.append((n, parent, values, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        values = [rng.randint(0, 255) for _ in range(n)]
        queries = [(rng.randint(0, n), rng.randrange(n)) for _ in range(200000)]
        cases.append((n, parent, values, queries))
    return cases
