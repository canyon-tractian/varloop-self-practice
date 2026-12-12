import random
import itertools

SPEC = '''
topological_order_lex_kth(nodes, edges, k)

Given a directed acyclic graph (DAG), return the kth lexicographically smallest topological ordering of the node labels.

- nodes: a list of distinct integer labels.
- edges: a list of [u, v] pairs meaning u must appear before v.
- k: an integer.
- Return a list of labels in topological order. Lexicographic order compares lists element-wise by integer labels.
- If k is not a positive integer or exceeds the number of topological orderings, return None.
- For empty nodes, return [].

Constraints: 1 <= len(nodes) <= 17, edges form a DAG, and k is an integer. The largest inputs must be solved in about one second.

Example: topological_order_lex_kth([1, 2, 3], [[1, 2], [1, 3]], 1) returns [1, 2, 3]; with k=2 it returns [1, 3, 2].
'''

ENTRY = "topological_order_lex_kth"

def brute(nodes, edges, k):
    if not isinstance(k, int) or k < 1:
        return None
    labels = list(nodes)
    orderings = []
    for p in itertools.permutations(labels):
        pos = {v: i for i, v in enumerate(p)}
        ok = True
        for u, v in edges:
            if pos[u] >= pos[v]:
                ok = False
                break
        if ok:
            orderings.append(list(p))
            if len(orderings) >= k:
                break
    if k <= len(orderings):
        return orderings[k - 1]
    return None

def gen_small(rng):
    tuples = [
        ([], [], 1),
        ([], [], 2),
        ([5], [], 1),
        ([5], [], 2),
        ([2, 1], [], 1),
        ([2, 1], [], 2),
        ([2, 1], [], 3),
        ([1, 2], [[1, 2]], 1),
        ([1, 2], [[1, 2]], 2),
        ([1, 2], [[2, 1]], 1),
        ([3, 1, 2], [[1, 2]], 1),
        ([3, 1, 2], [[1, 2]], 2),
        ([1, 2, 3], [[1, 3], [2, 3]], 1),
        ([1, 2, 3], [[1, 3], [2, 3]], 2),
        ([1, 2, 3], [[1, 3], [2, 3]], 3),
        ([1, 2, 3], [[1, 2], [2, 3]], 1),
        ([1, 2, 3], [[1, 2], [2, 3]], 2),
        ([1, 2, 3], [[1, 2], [1, 3]], 1),
        ([1, 2, 3], [[1, 2], [1, 3]], 2),
        ([1, 2, 3], [[1, 2], [1, 3]], 3),
        ([1, 2, 3, 4], [[1, 2], [1, 3], [2, 4], [3, 4]], 1),
        ([1, 2, 3, 4], [[1, 2], [1, 3], [2, 4], [3, 4]], 2),
        ([1, 2, 3, 4], [[1, 2], [1, 3], [2, 4], [3, 4]], 3),
        ([1, 2, 3, 4], [[1, 2], [1, 3], [2, 4], [3, 4]], 4),
        ([1, 2, 3, 4], [[1, 2], [1, 3], [2, 4], [3, 4]], 5),
    ]
    while len(tuples) < 25:
        n = rng.choice([0, 1, 2, 3, 4])
        labels = list(range(n))
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.35:
                    edges.append([perm[i], perm[j]])
        total = 0
        for p in itertools.permutations(labels):
            pos = {v: i for i, v in enumerate(p)}
            if all(pos[u] < pos[v] for u, v in edges):
                total += 1
        if total == 0:
            continue
        k = rng.choice([1, total, total + 1, 0])
        tuples.append((labels, edges, k))
    return tuples[:25]

def gen_large(rng):
    tuples = []
    for case in range(3):
        n = 17
        labels = list(range(n))
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.22:
                    edges.append([perm[i], perm[j]])
        index = {v: i for i, v in enumerate(labels)}
        pred = [set() for _ in range(n)]
        for u, v in edges:
            pred[index[v]].add(index[u])
        dp = [0] * (1 << n)
        dp[0] = 1
        for mask in range(1 << n):
            base = dp[mask]
            if base == 0:
                continue
            for i in range(n):
                bit = 1 << i
                if mask & bit:
                    continue
                ok = True
                for p in pred[i]:
                    if not ((mask >> p) & 1):
                        ok = False
                        break
                if ok:
                    dp[mask | bit] += base
        total = dp[(1 << n) - 1]
        if case == 0:
            k = 1
        elif case == 1:
            k = total
        else:
            k = total + 1
        tuples.append((labels, edges, k))
    return tuples
