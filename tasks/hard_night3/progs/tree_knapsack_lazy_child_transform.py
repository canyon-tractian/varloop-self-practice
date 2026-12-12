import itertools

SPEC = '''tree_knapsack_lazy_child_transform(n, parent, weights, values, add, cap, capacity)

You are given a rooted tree with n vertices numbered 0..n-1, root 0. parent[0] = -1 and parent[i] < i for i > 0. Each vertex i has nonnegative weight weights[i], nonnegative value values[i], and a lazy monotone transform on child weights f_i(x) = min(x + add[i], cap[i]).

For every vertex i, find the maximum total value of a set S of vertices in subtree(i) such that:
- i is in S;
- if j is in S and j != i, then parent[j] is in S;
- the total weight of S is at most capacity, where the weight of i is weights[i] and the weight of j != i is f_{parent[j]}(weights[j]).

Return a list aux of length n where aux[i] is that maximum value for vertex i. If weights[i] > capacity, aux[i] = -1. Otherwise aux[i] >= values[i].

Limits: 0 <= n <= 2000, 0 <= capacity <= 40, 0 <= weights[i] <= 10, 0 <= values[i] <= 100, 0 <= add[i] <= 5, 0 <= cap[i] <= 20. The solution must handle n = 2000 and capacity = 40 in about one second.

Worked example: n = 3, parent = [-1, 0, 0], weights = [1, 2, 2], values = [1, 10, 20], add = [0, 0, 0], cap = [10, 10, 10], capacity = 5. For i = 0, S = {0, 1, 2} has weight 1 + 2 + 2 = 5 and value 31, so aux[0] = 31. For i = 1, S = {1}, so aux[1] = 10. For i = 2, S = {2}, so aux[2] = 20. Return [31, 10, 20].'''

ENTRY = "tree_knapsack_lazy_child_transform"

def brute(n, parent, weights, values, add, cap, capacity):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    def subtree(i):
        res = []
        stack = [i]
        while stack:
            u = stack.pop()
            res.append(u)
            stack.extend(children[u])
        return res

    aux = []
    for i in range(n):
        if weights[i] > capacity:
            aux.append(-1)
            continue
        nodes = subtree(i)
        best = -10**18
        for mask in range(1, 1 << len(nodes)):
            S = {nodes[k] for k in range(len(nodes)) if (mask >> k) & 1}
            if i not in S:
                continue
            ok = True
            for j in S:
                if j != i and parent[j] not in S:
                    ok = False
                    break
            if not ok:
                continue
            weight = weights[i]
            for j in S:
                if j == i:
                    continue
                p = parent[j]
                weight += min(weights[j] + add[p], cap[p])
            if weight > capacity:
                continue
            value = sum(values[j] for j in S)
            if value > best:
                best = value
        aux.append(best)
    return aux

def gen_small(rng):
    tuples = [
        (0, [], [], [], [], [], 0),
        (1, [-1], [5], [10], [0], [10], 5),
        (1, [-1], [10], [10], [0], [10], 5),
        (2, [-1, 0], [2, 3], [5, 7], [0, 0], [10, 10], 5),
        (2, [-1, 0], [2, 3], [5, 7], [0, 0], [10, 10], 4),
        (2, [-1, 0], [1, 4], [1, 100], [5, 0], [10, 10], 6),
        (2, [-1, 0], [1, 8], [1, 100], [5, 0], [10, 10], 10),
        (2, [-1, 0], [1, 8], [1, 100], [5, 0], [10, 10], 11),
        (3, [-1, 0, 0], [1, 2, 2], [1, 10, 20], [0, 0, 0], [10, 10, 10], 5),
        (3, [-1, 0, 0], [1, 2, 2], [1, 10, 20], [0, 0, 0], [10, 10, 10], 4),
        (3, [-1, 0, 0], [1, 2, 2], [1, 10, 10], [0, 0, 0], [10, 10, 10], 3),
        (4, [-1, 0, 1, 2], [1, 1, 1, 1], [1, 2, 3, 4], [0, 0, 0, 0], [10, 10, 10, 10], 3),
        (4, [-1, 0, 1, 2], [1, 1, 1, 1], [1, 2, 3, 4], [0, 0, 0, 0], [10, 10, 10, 10], 4),
        (2, [-1, 0], [1, 5], [1, 100], [3, 0], [8, 8], 9),
        (2, [-1, 0], [1, 9], [1, 100], [5, 0], [10, 10], 10),
        (2, [-1, 0], [1, 9], [1, 100], [5, 0], [10, 10], 11),
        (3, [-1, 0, 0], [2, 2, 2], [5, 5, 5], [0, 0, 0], [10, 10, 10], 2),
        (3, [-1, 0, 0], [2, 2, 2], [5, 5, 5], [0, 0, 0], [10, 10, 10], 4),
        (5, [-1, 0, 0, 1, 1], [1, 1, 1, 1, 1], [1, 2, 3, 4, 5], [0, 0, 0, 0, 0], [10, 10, 10, 10, 10], 3),
        (5, [-1, 0, 0, 1, 1], [1, 1, 1, 1, 1], [1, 2, 3, 4, 5], [0, 0, 0, 0, 0], [10, 10, 10, 10, 10], 4),
    ]
    for _ in range(15):
        n = rng.randint(1, 5)
        parent = [-1] + [rng.randint(0, i - 1) for i in range(1, n)]
        weights = [rng.randint(0, 3) for _ in range(n)]
        values = [rng.randint(0, 9) for _ in range(n)]
        add = [rng.randint(0, 2) for _ in range(n)]
        cap = [rng.randint(2, 8) for _ in range(n)]
        capacity = rng.randint(0, 6)
        tuples.append((n, parent, weights, values, add, cap, capacity))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2000
        parent = [-1] + [rng.randint(0, i - 1) for i in range(1, n)]
        weights = [rng.randint(1, 4) for _ in range(n)]
        values = [rng.randint(1, 20) for _ in range(n)]
        add = [rng.randint(0, 2) for _ in range(n)]
        cap = [rng.randint(5, 15) for _ in range(n)]
        capacity = 40
        out.append((n, parent, weights, values, add, cap, capacity))
    return out
