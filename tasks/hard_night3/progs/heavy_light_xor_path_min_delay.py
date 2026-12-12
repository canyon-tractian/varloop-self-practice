SPEC = '''
heavy_light_xor_path_min_delay(n, parent, initial_weights, operations)

You are given a rooted tree with n nodes numbered 0..n-1, rooted at node 0. parent[i] is the parent of node i for i >= 1, and parent[0] is 0. Edge i connects i to parent[i]; edge 0 is unused. initial_weights is a list of length n where initial_weights[i] is the weight of edge i.

Operations are applied in order. Each operation is one of:
- ('set', u, v, w): set the weight of every edge on the unique path from u to v to w.
- ('query', u, v): return min(weights on path u-v) XOR max(weights on path u-v). If u == v, the path is empty and the answer is 0.

Return a list of integers: the answers to all 'query' operations, in the order they appear.

Rules:
- Nodes are 0..n-1; parent defines a valid rooted tree.
- Edge weights are integers from 0 to 2^30 - 1.
- n is at most 200000 and the number of operations is at most 200000.
- The solution must handle the largest inputs in about a second.
- Arguments and return values are plain Python literals.

Worked example:
n = 4
parent = [0, 0, 1, 1]
initial_weights = [0, 3, 5, 6]
operations = [('query', 2, 3), ('set', 2, 3, 7), ('query', 2, 3), ('query', 0, 2)]
The path 2-1-3 has edge weights 5 and 6, so the first query returns 5 XOR 6 = 3. The set operation changes both path edges to 7, so the second query returns 7 XOR 7 = 0. After that, the path 0-1-2 has edge weights 3 and 7, so the last query returns 3 XOR 7 = 4.
Return: [3, 0, 0, 4]
'''

ENTRY = "heavy_light_xor_path_min_delay"


def brute(n, parent, initial_weights, operations):
    weights = list(initial_weights)

    def path_edges(u, v):
        path_u = []
        x = u
        while x != 0:
            path_u.append(x)
            x = parent[x]
        path_v = []
        x = v
        while x != 0:
            path_v.append(x)
            x = parent[x]
        set_u = set(path_u)
        set_v = set(path_v)
        edges = []
        for x in path_u:
            if x in set_v:
                break
            edges.append(x)
        for x in path_v:
            if x in set_u:
                break
            edges.append(x)
        return edges

    answers = []
    for op in operations:
        if op[0] == 'set':
            _, u, v, w = op
            for e in path_edges(u, v):
                weights[e] = w
        elif op[0] == 'query':
            _, u, v = op
            es = path_edges(u, v)
            if not es:
                answers.append(0)
            else:
                vals = [weights[e] for e in es]
                answers.append(min(vals) ^ max(vals))
    return answers


def gen_small(rng):
    cases = [
        (1, [], [0], []),
        (1, [], [0], [('query', 0, 0)]),
        (2, [0], [5], [('query', 0, 1)]),
        (3, [0, 0], [0, 3, 5], [('query', 1, 2)]),
        (3, [0, 0], [0, 3, 5], [('set', 1, 2, 7), ('query', 1, 2)]),
        (3, [0, 0], [0, 4, 4], [('query', 1, 2)]),
        (3, [0, 0], [0, 0, (1 << 30) - 1], [('query', 1, 2)]),
        (4, [0, 0, 1, 1], [0, 3, 5, 6], [('query', 2, 3), ('set', 2, 3, 7), ('query', 2, 3), ('query', 0, 2)]),
        (4, [0, 0, 1, 1], [0, 3, 5, 6], [('query', 2, 3)]),
        (5, [0, 0, 1, 1, 2], [0, 1, 2, 3, 4], [('query', 3, 4)]),
        (5, [0, 0, 1, 1, 2], [0, 1, 2, 3, 4], [('set', 3, 4, 9), ('query', 3, 4)]),
        (6, [0, 0, 1, 1, 2, 2], [0, 8, 1, 2, 3, 4], [('query', 3, 5), ('query', 4, 5)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        parent = [0] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        weights = [0] + [rng.randrange(0, 8) for _ in range(n - 1)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randrange(n), rng.randrange(0, 8)))
            else:
                ops.append(('query', rng.randrange(n), rng.randrange(n)))
        cases.append((n, parent, weights, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        parent = [0] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        weights = [0] + [rng.randrange(0, 1 << 30) for _ in range(n - 1)]
        ops = []
        for _ in range(200000):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randrange(n), rng.randrange(0, 1 << 30)))
            else:
                ops.append(('query', rng.randrange(n), rng.randrange(n)))
        cases.append((n, parent, weights, ops))
    return cases
