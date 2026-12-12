SPEC = '''
tree_reroot_quantile_count(parent, values)

parent is a list of length n. parent[0] is -1. For i >= 1, parent[i] is the parent of node i, and the tree is rooted at node 0. values is a list of length n of integers.

For a node r, let subtree(r) be the set of nodes reachable from r following child pointers. Let size(r) = |subtree(r)|.

Define the before-rerooting condition C_sub(r):
    2 * |{u in subtree(r) : values[u] <= values[r]}| >= size(r)

After rerooting the tree at r, the whole tree is the subtree of r. Define the after-rerooting condition C_all(r):
    2 * |{u : values[u] <= values[r]}| >= n

Return the number of nodes r for which C_sub(r) != C_all(r).

Rules:
- 1 <= n <= 50000.
- 0 <= values[i] <= 1000000000.
- parent is always a valid rooted tree with root 0.
- Ties count as <=.
- A good solution must handle the largest inputs in about one second.

Worked example:
parent = [-1, 0, 0, 1, 1]
values = [5, 1, 4, 2, 3]
Returns 1.
'''

ENTRY = "tree_reroot_quantile_count"

def brute(parent, values):
    n = len(values)
    if n == 0:
        return 0
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    count = 0
    for r in range(n):
        sub = []
        stack = [r]
        while stack:
            u = stack.pop()
            sub.append(values[u])
            stack.extend(children[u])
        cnt_le_subtree = sum(1 for x in sub if x <= values[r])
        c_sub = 2 * cnt_le_subtree >= len(sub)

        cnt_le_all = sum(1 for x in values if x <= values[r])
        c_all = 2 * cnt_le_all >= n

        if c_sub != c_all:
            count += 1
    return count

def gen_small(rng):
    return [
        ([-1], [7]),
        ([-1, 0], [5, 5]),
        ([-1, 0], [1, 2]),
        ([-1, 0, 0], [3, 1, 2]),
        ([-1, 0, 1], [4, 3, 2]),
        ([-1, 0, 1, 2], [5, 4, 3, 2]),
        ([-1, 0, 1, 2], [1, 2, 3, 4]),
        ([-1, 0, 0, 1, 1], [9, 8, 7, 6, 5]),
        ([-1, 0, 0, 1, 1], [1, 1, 1, 1, 1]),
        ([-1, 0, 0, 1, 1], [5, 1, 1, 1, 1]),
        ([-1, 0, 0, 1, 1], [1, 5, 5, 5, 5]),
        ([-1, 0, 1, 0, 1], [2, 1, 3, 4, 5]),
        ([-1, 0, 1, 2, 3], [10, 9, 8, 7, 6]),
        ([-1, 0, 0, 1, 1, 2], [1, 2, 3, 4, 5, 6]),
        ([-1, 0, 0, 1, 1, 2], [6, 5, 4, 3, 2, 1]),
        ([-1, 0, 1, 0, 1, 2], [1, 2, 3, 4, 5, 6]),
        ([-1, 0, 0, 0, 0], [1, 2, 3, 4, 5]),
        ([-1, 0, 0, 0, 0], [5, 5, 5, 5, 5]),
        ([-1, 0, 1, 0, 1, 2, 3], [1, 2, 3, 4, 5, 6, 7]),
        ([-1, 0, 1, 0, 1, 2, 3], [7, 6, 5, 4, 3, 2, 1]),
        ([-1, 0, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6, 7]),
        ([-1, 0, 0, 1, 2, 3, 4], [7, 6, 5, 4, 3, 2, 1]),
        ([-1, 0, 0, 1, 1, 2, 2], [1, 2, 3, 4, 5, 6, 7]),
        ([-1, 0, 0, 1, 1, 2, 2], [7, 6, 5, 4, 3, 2, 1]),
        ([-1, 0, 0, 1, 1, 2, 2], [5, 5, 5, 5, 5, 5, 5]),
        ([-1, 0, 0, 1, 1, 2, 2], [1, 2, 2, 2, 2, 2, 2]),
        ([-1, 0, 0, 1, 1, 2, 2], [2, 1, 1, 1, 1, 1, 1]),
        ([-1, 0, 1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 6, 7]),
        ([-1, 0, 1, 2, 3, 4, 5], [7, 6, 5, 4, 3, 2, 1]),
        ([-1, 0, 0, 1, 0, 1, 0], [1, 2, 3, 4, 5, 6, 7]),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 50000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        values = [rng.randint(0, 1000000000) for _ in range(n)]
        result.append((parent, values))
    return result
