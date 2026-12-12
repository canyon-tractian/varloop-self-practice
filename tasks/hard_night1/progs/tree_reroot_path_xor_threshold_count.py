SPEC = '''
Given a rooted tree with n nodes (0-based), root node 0, node xor weights, and a threshold T, compute for every node v the number of nodes u in the subtree of v (including v itself) such that the xor of the weights on the path from v to u (inclusive of both endpoints) is strictly less than T.

Function signature:
tree_reroot_path_xor_threshold_count(n, parent, weights, T)

Input rules:
- n is an integer, 1 <= n <= 150000.
- parent is a list of length n. parent[0] == -1. For i > 0, 0 <= parent[i] < i, and parent[i] is the parent of i.
- weights is a list of length n of nonnegative integers. 0 <= weights[i] <= 1048575.
- T is a nonnegative integer, 0 <= T <= 1048575.
- The xor of a path is the bitwise xor of weights[x] for every node x on the path, including both endpoints.
- A node u is a descendant of v when u == v or u is reachable from v by following children.
- The comparison is strict: path xor < T, not <=.

Return value:
- A list of length n, where element v is the count described above for node v.

Limits:
- The solution must handle n = 150000 in about one second.

Worked example:
tree_reroot_path_xor_threshold_count(4, [-1, 0, 0, 1], [1, 2, 4, 8], 5)
returns [2, 1, 1, 0].
'''

ENTRY = "tree_reroot_path_xor_threshold_count"

def brute(n, parent, weights, T):
    def is_descendant(v, u):
        x = u
        while x != -1:
            if x == v:
                return True
            x = parent[x]
        return False

    def path_xor(v, u):
        x = u
        acc = 0
        while True:
            acc ^= weights[x]
            if x == v:
                break
            x = parent[x]
        return acc

    result = []
    for v in range(n):
        count = 0
        for u in range(n):
            if is_descendant(v, u) and path_xor(v, u) < T:
                count += 1
        result.append(count)
    return result

def gen_small(rng):
    cases = [
        (1, [-1], [0], 0),
        (1, [-1], [0], 1),
        (1, [-1], [5], 5),
        (1, [-1], [5], 6),
        (1, [-1], [1048575], 1048575),
        (2, [-1, 0], [3, 4], 10),
        (2, [-1, 0], [3, 4], 7),
        (2, [-1, 0], [0, 0], 0),
        (2, [-1, 0], [0, 0], 1),
        (2, [-1, 0], [7, 8], 15),
        (2, [-1, 0], [7, 8], 16),
        (2, [-1, 0], [1048575, 1048575], 1048575),
        (3, [-1, 0, 0], [5, 5, 5], 5),
        (4, [-1, 0, 0, 1], [1, 2, 4, 8], 5),
        (4, [-1, 0, 0, 1], [1, 2, 4, 8], 4),
        (4, [-1, 0, 0, 1], [1, 2, 4, 8], 10),
        (4, [-1, 0, 0, 1], [1, 2, 4, 8], 11),
        (4, [-1, 0, 0, 1], [1, 2, 4, 8], 12),
        (4, [-1, 0, 1, 2], [1, 2, 4, 8], 15),
        (4, [-1, 0, 1, 2], [1, 2, 4, 8], 16),
        (5, [-1, 0, 0, 0, 1], [1, 2, 4, 8, 16], 3),
        (5, [-1, 0, 1, 2, 3], [1, 2, 4, 8, 16], 31),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 7)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        weights = [rng.randint(0, 7) for _ in range(n)]
        T = rng.randint(0, 8)
        cases.append((n, parent, weights, T))
    return cases

def gen_large(rng):
    cases = []
    n = 150000
    for _ in range(3):
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        weights = [rng.randint(0, 1048575) for _ in range(n)]
        T = rng.randint(0, 1048575)
        cases.append((n, parent, weights, T))
    return cases
