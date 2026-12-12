import random

SPEC = '''
tree_reroot_min_edge_xor(n, parent, labels)

Given a rooted tree on n nodes, node 0 is the root. parent[0] is -1 and 0 <= parent[i] < i for i >= 1, so parent defines a rooted tree. labels[0] is ignored; labels[i] is the xor label of the edge between parent[i] and i. Labels are nonnegative integers.

A leaf is a node with no children in the rooted tree. For every node v, consider every leaf reachable from v by moving away from the root. For such a leaf ell, let path_min(v, ell) be the minimum labels[i] over edges on the path from v to ell. The required answer for v is:

    min over all such leaves ell of path_min(v, ell)

For a leaf v, the path has no edges and the answer is 0.

Return a list ans of length n, where ans[v] is the answer for node v.

Limits: 0 <= n <= 200000. labels[i] are integers in [0, 2^30 - 1]. The solution must handle n = 200000 in about one second.

Worked example:
    n = 4
    parent = [-1, 0, 0, 1]
    labels = [0, 5, 3, 7]
    Leaves are nodes 2 and 3.
    ans[0] = min(3, min(5, 7)) = min(3, 5) = 3
    ans[1] = 7
    ans[2] = 0
    ans[3] = 0
    return [3, 7, 0, 0]
'''

ENTRY = "tree_reroot_min_edge_xor"

def brute(n, parent, labels):
    if n == 0:
        return []
    children = [[] for _ in range(n)]
    for i in range(1, n):
        p = parent[i]
        children[p].append(i)

    def solve(u, cur):
        if not children[u]:
            return 0 if cur is None else cur
        best = None
        for v in children[u]:
            m = labels[v] if cur is None else min(cur, labels[v])
            val = solve(v, m)
            best = val if best is None else min(best, val)
        return best

    return [solve(i, None) for i in range(n)]

def gen_small(rng):
    cases = []
    cases.append((0, [], []))
    cases.append((1, [-1], [0]))
    cases.append((2, [-1, 0], [0, 9]))
    cases.append((3, [-1, 0, 0], [0, 4, 7]))
    cases.append((4, [-1, 0, 0, 1], [0, 5, 3, 7]))
    cases.append((5, [-1, 0, 1, 2, 3], [0, 8, 2, 6, 1]))
    cases.append((5, [-1, 0, 0, 1, 1], [0, 0, 5, 0, 9]))
    cases.append((6, [-1, 0, 0, 0, 1, 2], [0, 1, 2, 3, 4, 5]))
    cases.append((7, [-1, 0, 1, 1, 2, 2, 3], [0, 15, 1, 2, 3, 4, 5]))
    for _ in range(18):
        n = rng.randint(1, 12)
        parent = [-1]
        labels = [0]
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            parent.append(p)
            labels.append(rng.randint(0, 15))
        cases.append((n, parent, labels))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        parent = [-1]
        labels = [0]
        for i in range(1, n):
            p = rng.randint(0, i - 1)
            parent.append(p)
            labels.append(rng.randint(0, (1 << 30) - 1))
        cases.append((n, parent, labels))
    return cases
