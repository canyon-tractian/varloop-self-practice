import random

SPEC = '''binary_trie_lca_rank_batch(children, order, pairs)

Build a binary trie from `children`: `children[i]` is a pair `(left, right)` for node `i`, where `-1` means missing. Node `0` is the root. `order` is a permutation of `0..len(children)-1`, giving a global node order. For each pair `(u, v)` in `pairs`, find the least common ancestor of `u` and `v` in the trie and return its rank: the 0-based position of that ancestor in `order`. Return a list of ranks in the same order as `pairs`.

Input limits: up to 100000 nodes, up to 20000 pairs, and `order` is a permutation of all node ids. The solution must handle the largest inputs in about a second.

Example:
children = [(1, 2), (-1, -1), (3, -1), (-1, -1)]
order = [2, 0, 3, 1]
pairs = [(1, 3), (2, 3)]
return [1, 0]
'''

ENTRY = "binary_trie_lca_rank_batch"

def brute(children, order, pairs):
    n = len(children)
    parent = [-1] * n
    depth = [0] * n
    stack = [0]
    while stack:
        u = stack.pop()
        left, right = children[u]
        for v in (left, right):
            if v != -1:
                parent[v] = u
                depth[v] = depth[u] + 1
                stack.append(v)

    rank = [0] * n
    for i, node in enumerate(order):
        rank[node] = i

    def lca(a, b):
        while depth[a] > depth[b]:
            a = parent[a]
        while depth[b] > depth[a]:
            b = parent[b]
        while a != b:
            a = parent[a]
            b = parent[b]
        return a

    return [rank[lca(a, b)] for a, b in pairs]

def gen_small(rng):
    cases = []

    cases.append(([(-1, -1)], [0], []))
    cases.append(([(-1, -1)], [0], [(0, 0)]))
    cases.append(([(1, -1), (-1, -1)], [0, 1], [(0, 1), (1, 0), (1, 1)]))
    cases.append(([(1, 2), (-1, -1), (3, -1), (-1, -1)], [2, 0, 3, 1], [(1, 3), (2, 3), (0, 3)]))
    cases.append(([(1, -1), (2, -1), (3, -1), (-1, -1)], [3, 2, 1, 0], [(0, 3), (1, 3), (2, 3)]))
    cases.append(([(1, 2), (3, -1), (-1, 4), (-1, -1), (-1, -1)], [4, 3, 2, 1, 0], [(3, 4), (1, 4), (2, 3)]))

    while len(cases) < 30:
        n = rng.randint(1, 10)
        children = [(-1, -1) for _ in range(n)]
        for i in range(1, n):
            p = rng.randrange(i)
            bit = rng.randrange(2)
            left, right = children[p]
            if bit == 0:
                left = i
            else:
                right = i
            children[p] = (left, right)
        order = list(range(n))
        rng.shuffle(order)
        m = rng.randint(0, 6)
        pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(m)]
        cases.append((children, order, pairs))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        children = [(-1, -1) for _ in range(n)]
        for i in range(1, n):
            children[i - 1] = (i, -1)
        order = list(range(n))
        rng.shuffle(order)
        pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(20000)]
        cases.append((children, order, pairs))
    return cases
