SPEC = '''
batch_median_rank_on_subtree_xor_queries(children, values, queries)

children: list of lists length n; children[i] lists the children of node i. Node 0 is the root; every node is reachable from 0 and the graph is a tree.
values: list of n integers, 0 <= values[i] < 2^31.
queries: list of q node indices, 0 <= v < n.

For each queried node v, let S(v) be the multiset { values[u] : u is in the subtree rooted at v }. Let x(v) be the bitwise xor of all elements of S(v). Let s(v) be S(v) sorted ascending. Let m = len(s(v)). The median is s(v)[(m - 1) // 2] using 0-based indexing. The median rank is 1 + (number of elements in s(v) strictly smaller than the median), equivalently the 1-based position of the first occurrence of the median in s(v).

Return a list of q tuples (x(v), rank(v)), in the same order as queries.

Limits: 1 <= n <= 100000, 1 <= q <= 100000, values fit in 31 bits. The tree may be a path. A solution must handle the largest inputs in about one second.

Example: children = [[1, 2], [], []], values = [1, 2, 3], queries = [0, 1]. For v = 0, S = [1, 2, 3], x = 0, s = [1, 2, 3], median = 2, rank = 2, so the answer is (0, 2). For v = 1, S = [2], x = 2, median = 2, rank = 1, so the answer is (2, 1). Result: [(0, 2), (2, 1)].
'''

ENTRY = "batch_median_rank_on_subtree_xor_queries"


def brute(children, values, queries):
    n = len(children)

    def subtree_values(v):
        out = []
        stack = [v]
        while stack:
            u = stack.pop()
            out.append(values[u])
            stack.extend(children[u])
        return out

    answers = []
    for v in queries:
        s = sorted(subtree_values(v))
        x = 0
        for val in s:
            x ^= val
        m = len(s)
        median = s[(m - 1) // 2]
        rank = s.index(median) + 1
        answers.append((x, rank))
    return answers


def gen_small(rng):
    cases = [
        ([[]], [5], [0]),
        ([[1], []], [3, 7], [0, 1]),
        ([[1], [2], []], [1, 2, 3], [0, 1, 2]),
        ([[1, 2], [], []], [5, 5, 5], [0]),
        ([[1, 2], [3], [], []], [1, 1, 2, 2], [0, 1]),
        ([[1], []], [0, 2147483647], [0]),
        ([[1, 2, 3], [], [], []], [9, 1, 9, 1], [0, 1, 2, 3]),
        ([[1], [2], [3], []], [4, 4, 4, 4], [0]),
        ([[1, 2], [3], [4], [], []], [7, 8, 9, 10, 11], [0, 1, 2]),
        ([[1], []], [2147483647, 2147483647], [0]),
        ([[1, 2], [], []], [0, 0, 0], [0, 1, 2]),
        ([[1, 2, 3, 4], [], [], [], []], [1, 2, 3, 4, 5], [0]),
        ([[1], [2], []], [10, 20, 30], [0, 0, 1]),
        ([[1, 2], [3, 4], [], [], []], [1, 2, 3, 4, 5], [0, 1, 2]),
        ([[1, 2, 3], [], [], []], [1, 2, 2, 3], [0]),
        ([[1, 2], [], []], [8, 8, 1], [0]),
        ([[1], []], [100, 200], [0, 0]),
        ([[]], [0], [0]),
    ]
    for _ in range(20):
        n = rng.randint(1, 9)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            p = rng.randrange(i)
            children[p].append(i)
        values = [rng.randint(0, 20) for _ in range(n)]
        q = rng.randint(1, n)
        queries = [rng.randrange(n) for _ in range(q)]
        cases.append((children, values, queries))
    return cases


def gen_large(rng):
    cases = []
    n = 100000
    for kind in ("random", "star", "balanced"):
        children = [[] for _ in range(n)]
        if kind == "star":
            for i in range(1, n):
                children[0].append(i)
        elif kind == "balanced":
            for i in range(n):
                left = 2 * i + 1
                right = 2 * i + 2
                if left < n:
                    children[i].append(left)
                if right < n:
                    children[i].append(right)
        else:
            for i in range(1, n):
                p = rng.randrange(i)
                children[p].append(i)
        values = [rng.getrandbits(31) for _ in range(n)]
        queries = [rng.randrange(n) for _ in range(n)]
        cases.append((children, values, queries))
    return cases
