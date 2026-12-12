import random
import itertools

SPEC = '''
minimum_linear_extension_xor_cost(n, edges, weights)

You are given a finite poset on elements 0..n-1 and an array weights of length n.
edges is a list of [u, v] pairs meaning u must appear before v in the chosen order.
The graph defined by edges is acyclic. A linear extension is a permutation p of
0..n-1 such that for every edge [u, v], position(u) < position(v).

For a linear extension p = (p_1, ..., p_n), define:
  prefix_0 = 0
  prefix_k = prefix_{k-1} XOR weights[p_k]   for k = 1..n
The cost of p is sum_{k=1..n} prefix_k.

Return the minimum cost over all linear extensions.

Limits: 0 <= n <= 10000; 0 <= weights[i] < 2^31; edges are valid acyclic
pairs with 0 <= u, v < n and u != v. The solution must handle the largest
sizes in about a second.

Worked example:
  minimum_linear_extension_xor_cost(3, [[0, 1]], [1, 2, 4]) == 11
  The optimal order is (0, 1, 2): prefix XORs are 1, 3, 7, and 1 + 3 + 7 = 11.
'''

ENTRY = "minimum_linear_extension_xor_cost"

def brute(n, edges, weights):
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for idx, v in enumerate(perm):
            pos[v] = idx
        ok = True
        for u, v in edges:
            if pos[u] >= pos[v]:
                ok = False
                break
        if not ok:
            continue
        acc = 0
        total = 0
        for v in perm:
            acc ^= weights[v]
            total += acc
        if best is None or total < best:
            best = total
    return best

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [7]),
        (2, [], [5, 5]),
        (2, [[0, 1]], [3, 4]),
        (2, [[1, 0]], [9, 1]),
        (3, [], [0, 0, 0]),
        (3, [[0, 1], [1, 2]], [1, 2, 4]),
        (3, [[0, 2], [1, 2]], [8, 8, 1]),
        (3, [[0, 1], [0, 2]], [4, 4, 4]),
        (4, [], [1, 2, 4, 8]),
        (4, [[0, 1], [2, 3]], [1, 2, 3, 4]),
        (4, [[0, 2], [1, 2], [0, 3], [1, 3]], [1, 2, 3, 4]),
        (5, [], [0, 1, 2, 3, 4]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], [7, 7, 7, 7, 7]),
        (5, [[0, 2], [1, 2], [2, 4]], [1, 2, 3, 4, 5]),
        (6, [], [0, 1, 2, 3, 4, 5]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], [2**31 - 1] * 6),
        (6, [[0, 3], [1, 3], [2, 3], [3, 4], [3, 5]], [1, 2, 3, 4, 5, 6]),
        (3, [[0, 1], [1, 2], [0, 2]], [5, 5, 5]),
        (4, [[0, 1], [1, 2], [0, 2], [2, 3]], [9, 9, 9, 9]),
        (2, [[0, 1]], [2**31, 2**31 - 1]),
        (3, [], [2**31, 2**31, 1]),
        (5, [[0, 1], [2, 3], [1, 4], [3, 4]], [3, 1, 4, 1, 5]),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [0, 5]], [1] * 6),
        (4, [[0, 2], [1, 2], [2, 3]], [0, 0, 0, 0]),
        (3, [[0, 1], [0, 1]], [2, 3, 4]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        order = list(range(n))
        rng.shuffle(order)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append([order[i], order[j]])
        weights = [rng.randint(0, 15) for _ in range(n)]
        cases.append((n, edges, weights))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 10000
        edges = [[i, i + 1] for i in range(n - 1)]
        weights = [rng.getrandbits(31) for _ in range(n)]
        cases.append((n, edges, weights))
    return cases
