SPEC = '''
tree_reroot_costly_xor_path_count_under_depth_order(parent, a, target, pattern)

Count ordered root-to-node paths whose root-side XOR contribution equals target and whose depth parity matches a bit pattern.

Input:
- parent: list of length n. parent[0] == -1. For i >= 1, 0 <= parent[i] < i. This defines a rooted tree with root 0.
- a: list of length n. 0 <= a[i] < 2**30.
- target: integer with 0 <= target < 2**30.
- pattern: string of length m >= 1 over '0' and '1'.

Definitions:
- depth(0) = 0; depth(v) = depth(parent[v]) + 1.
- subtree(v) is the set of nodes reachable from v by following parent-inverse edges.
- outside_xor(v) is the XOR of a[u] over all u not in subtree(v). For the root this is the empty XOR, i.e. 0.
- For a node v at depth d, required_bit = int(pattern[d % m]).

Return the number of nodes v such that:
1. outside_xor(v) == target, and
2. (d % 2) == required_bit, where d = depth(v).

Each counted node corresponds to one ordered root-to-node path.

Limits:
- n up to 200000.
- m up to 64.
- a[i] and target up to 2**30 - 1.
- A correct solution must handle the largest sizes in about a second.

Worked example:
parent = [-1, 0, 1]
a = [1, 2, 4]
target = 3
pattern = "0"

depths are 0, 1, 2. subtree XORs are: node 2 -> 4, node 1 -> 2 ^ 4 = 6, root -> 1 ^ 2 ^ 4 = 7.
outside_xor values are: node 2 -> 7 ^ 4 = 3, node 1 -> 7 ^ 6 = 1, root -> 7 ^ 7 = 0.
pattern "0" requires bit 0 for every depth. Only node 2 has outside_xor 3 and depth parity 0, so the return value is 1.
'''

ENTRY = "tree_reroot_costly_xor_path_count_under_depth_order"

def brute(parent, a, target, pattern):
    n = len(parent)
    if n == 0:
        return 0
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    depth = [0] * n
    stack = [0]
    while stack:
        u = stack.pop()
        for v in children[u]:
            depth[v] = depth[u] + 1
            stack.append(v)

    total = 0
    for x in a:
        total ^= x

    count = 0
    m = len(pattern)
    for v in range(n):
        sub = 0
        stack = [v]
        while stack:
            u = stack.pop()
            sub ^= a[u]
            stack.extend(children[u])
        outside = total ^ sub
        d = depth[v]
        required = 1 if pattern[d % m] == '1' else 0
        if outside == target and (d % 2) == required:
            count += 1
    return count

def gen_small(rng):
    return [
        ([], [], 0, "0"),
        ([-1], [5], 0, "0"),
        ([-1], [5], 0, "1"),
        ([-1], [5], 5, "0"),
        ([-1, 0], [1, 2], 1, "1"),
        ([-1, 0], [1, 2], 1, "0"),
        ([-1, 0, 0], [1, 2, 3], 0, "0"),
        ([-1, 0, 0], [1, 2, 3], 2, "1"),
        ([-1, 0, 1], [1, 2, 4], 3, "0"),
        ([-1, 0, 1], [1, 2, 4], 3, "1"),
        ([-1, 0, 1], [1, 2, 4], 1, "1"),
        ([-1, 0, 1], [1, 2, 4], 0, "0"),
        ([-1, 0, 1], [1, 2, 4], 3, "01"),
        ([-1, 0, 1], [1, 2, 4], 3, "001"),
        ([-1, 0, 1], [1, 2, 4], 3, "0001"),
        ([-1, 0, 1], [1, 2, 4], 3, "00001"),
        ([-1, 0, 1], [1, 2, 4], 3, "000001"),
        ([-1, 0, 1], [1, 2, 4], 3, "0000001"),
        ([-1, 0], [2**30 - 1, 2**30 - 1], 0, "0"),
        ([-1, 0], [2**30 - 1, 0], 2**30 - 1, "1"),
        ([-1, 0, 0], [0, 0, 0], 0, "1"),
        ([-1, 0, 1], [1, 2, 4], 3, "11"),
        ([-1, 0, 1], [1, 2, 4], 3, "10"),
        ([-1, 0, 1], [1, 2, 4], 3, "101"),
        ([-1, 0, 1], [1, 2, 4], 3, "010"),
        ([-1, 0, 1], [1, 2, 4], 3, "0101"),
        ([-1, 0, 1], [1, 2, 4], 3, "01010"),
        ([-1, 0, 1], [1, 2, 4], 3, "010101"),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        a = [rng.randrange(1 << 30) for _ in range(n)]
        target = rng.randrange(1 << 30)
        m = rng.randint(1, 64)
        pattern = ''.join('1' if rng.random() < 0.5 else '0' for _ in range(m))
        cases.append((parent, a, target, pattern))
    return cases
