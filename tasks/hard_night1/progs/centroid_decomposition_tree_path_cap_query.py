import random

SPEC = '''
Given a rooted tree with nodes 0..n-1 and root 0, compute, for every distinct query node q, the maximum score of a walk from 0 to q in the undirected tree.

A walk is a sequence v_0, v_1, ..., v_L of nodes such that:
- v_0 = 0 and v_L = q;
- consecutive nodes are adjacent in the undirected tree;
- each node v appears at most cap[v] times in the sequence, including the start and end visits.

The score of a walk is the sum of weight[v_t] over t = 0..L.

Return a dictionary mapping each distinct query node q to the maximum possible score. Duplicate queries are answered once.

Input:
- n: number of nodes, 1 <= n <= 1500.
- parent: list of length n. parent[0] = -1. For v > 0, 0 <= parent[v] < v. This defines a rooted tree.
- weight: list of length n of integers, -1000000 <= weight[v] <= 1000000.
- cap: list of length n of integers, 1 <= cap[v] <= 2.
- queries: list of length between 1 and n; each query is a valid node index.

The solution must handle the largest allowed inputs in about a second.

Worked example:
n = 2
parent = [-1, 0]
weight = [1, 2]
cap = [2, 2]
queries = [0, 1]

For q = 0, the best walk is 0, 1, 0 with score 1 + 2 + 1 = 4.
For q = 1, the best walk is 0, 1, 0, 1 with score 1 + 2 + 1 + 2 = 6.

Return {0: 4, 1: 6}.
'''

ENTRY = "centroid_decomposition_tree_path_cap_query"


def brute(n, parent, weight, cap, queries):
    adj = [[] for _ in range(n)]
    for v in range(1, n):
        p = parent[v]
        adj[p].append(v)
        adj[v].append(p)

    answers = {}
    for q in dict.fromkeys(queries):
        memo = {}

        def dfs(u, counts):
            if u == q:
                return 0
            key = (u, counts)
            if key in memo:
                return memo[key]
            best = -10 ** 18
            for v in adj[u]:
                if counts[v] >= cap[v]:
                    continue
                new_counts = list(counts)
                new_counts[v] += 1
                value = weight[v] + dfs(v, tuple(new_counts))
                if value > best:
                    best = value
            memo[key] = best
            return best

        initial = tuple(1 if i == 0 else 0 for i in range(n))
        answers[q] = weight[0] + dfs(0, initial)
    return answers


def gen_small(rng):
    cases = [
        (1, [-1], [5], [1], [0]),
        (1, [-1], [-7], [2], [0]),
        (2, [-1, 0], [1, 2], [1, 1], [1]),
        (2, [-1, 0], [1, 2], [2, 2], [0, 1]),
        (3, [-1, 0, 1], [1, 2, 3], [1, 1, 1], [2]),
        (3, [-1, 0, 1], [1, 2, 3], [2, 2, 2], [2]),
        (3, [-1, 0, 1], [-5, -5, -5], [2, 2, 2], [2]),
        (4, [-1, 0, 0, 2], [1, -2, 3, -4], [1, 1, 1, 1], [3]),
        (4, [-1, 0, 0, 2], [1, -2, 3, -4], [2, 2, 2, 2], [3]),
        (5, [-1, 0, 1, 1, 3], [2, -1, 4, -2, 5], [1, 2, 1, 2, 1], [4]),
        (5, [-1, 0, 1, 2, 3], [0, 0, 0, 0, 0], [2, 2, 2, 2, 2], [4]),
        (6, [-1, 0, 1, 2, 3, 4], [1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2], [5]),
        (6, [-1, 0, 0, 0, 0, 0], [3, -1, -1, -1, -1, -1], [2, 2, 2, 2, 2, 2], [5]),
        (4, [-1, 0, 1, 1], [10, -10, 10, -10], [2, 2, 2, 2], [3]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        parent = [-1] * n
        for v in range(1, n):
            parent[v] = rng.randint(0, v - 1)
        weight = [rng.randint(-4, 5) for _ in range(n)]
        cap = [rng.randint(1, 2) for _ in range(n)]
        queries = list(range(n))
        rng.shuffle(queries)
        if rng.random() < 0.35:
            queries = queries[: rng.randint(1, n)]
        cases.append((n, parent, weight, cap, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        parent = [-1] * n
        for v in range(1, n):
            parent[v] = rng.randint(0, v - 1)
        weight = [rng.randint(-80, 120) for _ in range(n)]
        cap = [rng.randint(1, 2) for _ in range(n)]
        cap[1] = 2
        cap[2] = 2
        queries = list(range(n))
        cases.append((n, parent, weight, cap, queries))
    return cases
