import random

SPEC = '''
hld_path_xor_add_remove(n, parent, edge_weight, initial_values, operations) -> list[int]

You are given a rooted tree with n nodes numbered 1..n. Node 1 is the root.
parent[1] = 0, and for i > 1 parent[i] is the parent of i. edge_weight has length n+1,
edge_weight[1] = 0, and edge_weight[i] is the weight of the edge parent[i]-i.
initial_values has length n+1 and gives the initial value of each node.

For each node i define key_i = current_value[i] xor edge_weight[i].
Operations are applied in order:
- ('add', i, delta): add delta to current_value[i].
- ('path_xor', u, v): return the xor of key_i over all nodes i on the unique path from u to v.

Return a list containing the answers to all ('path_xor', u, v) operations, in the order they appear.
Do not return anything for ('add', i, delta) operations.

Constraints:
- 1 <= n <= 150000.
- 1 <= len(operations) <= 150000.
- 0 <= edge_weight[i], initial_values[i], delta < 2**31.
- parent is a valid rooted tree parent array.
- The solution must handle the largest sizes in about one second.

Worked example:
n = 3
parent = [0, 1, 1]
edge_weight = [0, 5, 3]
initial_values = [1, 2, 4]
operations = [('add', 2, 1), ('path_xor', 1, 2), ('path_xor', 2, 3)]

Initially keys are: key_1 = 1 xor 0 = 1, key_2 = 2 xor 5 = 7, key_3 = 4 xor 3 = 7.
After add node 2 by 1, value_2 = 3, so key_2 = 3 xor 5 = 6.
path_xor(1, 2): path nodes 1,2 -> 1 xor 6 = 7.
path_xor(2, 3): path nodes 2,1,3 -> 6 xor 1 xor 7 = 0.
Return [7, 0].
'''

ENTRY = "hld_path_xor_add_remove"


def brute(n, parent, edge_weight, initial_values, operations):
    values = list(initial_values)
    answers = []
    for op in operations:
        if op[0] == 'add':
            _, i, delta = op
            values[i] += delta
        else:
            _, u, v = op
            anc_u = set()
            x = u
            while x != 0:
                anc_u.add(x)
                x = parent[x]
            anc_v = set()
            x = v
            while x != 0:
                anc_v.add(x)
                x = parent[x]
            x = u
            while x not in anc_v:
                x = parent[x]
            lca = x
            path_u = []
            x = u
            while True:
                path_u.append(x)
                if x == lca:
                    break
                x = parent[x]
            path_v = []
            x = v
            while True:
                path_v.append(x)
                if x == lca:
                    break
                x = parent[x]
            path = path_u + list(reversed(path_v[:-1]))
            acc = 0
            for i in path:
                acc ^= values[i] ^ edge_weight[i]
            answers.append(acc)
    return answers


def gen_small(rng):
    tuples = [
        (1, [0], [0], [7], [('path_xor', 1, 1)]),
        (1, [0], [0], [3], [('add', 1, 5), ('path_xor', 1, 1)]),
        (2, [0, 1], [0, 9], [1, 2], [('path_xor', 1, 2)]),
        (3, [0, 1, 1], [0, 5, 3], [1, 2, 4], [('add', 2, 1), ('path_xor', 1, 2), ('path_xor', 2, 3)]),
        (4, [0, 1, 2, 2], [0, 1, 2, 4], [8, 7, 6, 5], [('path_xor', 1, 4), ('add', 3, 1), ('path_xor', 1, 4)]),
        (5, [0, 1, 2, 3, 4], [0, 1, 2, 3, 4], [1, 2, 3, 4, 5], [('path_xor', 1, 5), ('path_xor', 2, 4), ('add', 5, 10), ('path_xor', 1, 5)]),
        (6, [0, 1, 1, 1, 1, 1], [0, 1, 2, 4, 8, 16], [0, 0, 0, 0, 0, 0], [('path_xor', 1, 6), ('add', 6, 255), ('path_xor', 1, 6)]),
        (5, [0, 1, 2, 3, 4], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [('add', 1, 7), ('add', 5, 9), ('path_xor', 1, 5)]),
        (3, [0, 1, 2], [0, 0, 0], [1, 2, 4], [('path_xor', 1, 3), ('path_xor', 3, 1)]),
        (2, [0, 1], [0, 0], [0, 0], [('add', 2, 0), ('path_xor', 1, 2)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 8)
        parent = [0] * (n + 1)
        for i in range(2, n + 1):
            parent[i] = rng.randint(1, i - 1)
        edge_weight = [0] * (n + 1)
        for i in range(2, n + 1):
            edge_weight[i] = rng.randint(0, 15)
        initial_values = [0] * (n + 1)
        for i in range(1, n + 1):
            initial_values[i] = rng.randint(0, 15)
        ops = []
        for _ in range(rng.randint(1, 12)):
            if rng.random() < 0.4:
                ops.append(('add', rng.randint(1, n), rng.randint(0, 15)))
            else:
                ops.append(('path_xor', rng.randint(1, n), rng.randint(1, n)))
        tuples.append((n, parent, edge_weight, initial_values, ops))
    return tuples[:30]


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 150000
        parent = [0] * (n + 1)
        for i in range(2, n + 1):
            parent[i] = rng.randint(1, i - 1)
        edge_weight = [0] * (n + 1)
        for i in range(2, n + 1):
            edge_weight[i] = rng.randint(0, (1 << 20) - 1)
        initial_values = [0] * (n + 1)
        for i in range(1, n + 1):
            initial_values[i] = rng.randint(0, (1 << 31) - 1)
        ops = []
        for _ in range(150000):
            if rng.random() < 0.35:
                ops.append(('add', rng.randint(1, n), rng.randint(0, (1 << 31) - 1)))
            else:
                ops.append(('path_xor', rng.randint(1, n), rng.randint(1, n)))
        tuples.append((n, parent, edge_weight, initial_values, ops))
    return tuples
