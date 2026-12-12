SPEC = '''
tournament_xor_lex_rank_count(n, edges, xor_values, target_xor, rank_limit) -> int

You are given a directed graph on vertices 0..n-1. Every edge [u, v] means u must appear before v. The graph is guaranteed to be acyclic. A topological order is a permutation of 0..n-1 that respects every edge.

For a permutation p, define its xor value as xor of xor_values[p[i]] for i in 0..n-1. The xor of an empty sequence is 0.

Define the lexicographic rank of p as its 0-based index among all n! permutations of 0..n-1, ordered lexicographically by vertex labels. For n = 0, the only rank is 0.

Return the number of topological orders p such that:
1. xor of xor_values[p[i]] equals target_xor; and
2. lexicographic rank of p is >= rank_limit.

Input limits: 0 <= n <= 20. edges contains at most n*(n-1)/2 directed edges with 0 <= u,v < n and u != v. xor_values has length n. target_xor is a nonnegative integer. rank_limit is a nonnegative integer, possibly as large as n!. The solution must handle the largest sizes in about a second.

Worked example:
tournament_xor_lex_rank_count(2, [[0, 1]], [1, 2], 3, 0)
The only topological order is [0, 1]. Its xor value is 1 xor 2 = 3. Its lexicographic rank is 0. Since 0 >= 0, the answer is 1.
'''

ENTRY = "tournament_xor_lex_rank_count"

def brute(n, edges, xor_values, target_xor, rank_limit):
    import itertools
    import math

    pos = [0] * n
    count = 0
    for p in itertools.permutations(range(n)):
        for i, v in enumerate(p):
            pos[v] = i
        ok = True
        for e in edges:
            u, v = e
            if pos[u] >= pos[v]:
                ok = False
                break
        if not ok:
            continue

        xor_val = 0
        for v in p:
            xor_val ^= xor_values[v]
        if xor_val != target_xor:
            continue

        remaining = list(range(n))
        rank = 0
        for v in p:
            smaller = 0
            for x0 in remaining:
                if x0 < v:
                    smaller += 1
            rank += smaller * math.factorial(len(remaining) - 1)
            remaining.remove(v)

        if rank >= rank_limit:
            count += 1
    return count

def gen_small(rng):
    import math

    tuples = [
        (0, [], [], 0, 0),
        (0, [], [], 0, 1),
        (1, [], [7], 7, 0),
        (1, [], [7], 7, 1),
        (1, [], [7], 8, 0),
        (2, [[0, 1]], [1, 2], 3, 0),
        (2, [[0, 1]], [1, 2], 3, 1),
        (2, [], [3, 3], 0, 0),
        (2, [], [3, 3], 0, 2),
        (3, [[0, 1], [1, 2]], [1, 2, 4], 7, 0),
        (3, [[0, 1], [0, 2], [1, 2]], [1, 2, 4], 7, 6),
        (3, [], [5, 5, 5], 5, 0),
        (4, [[0, 1], [2, 3]], [1, 2, 3, 4], 0, 0),
        (4, [[0, 1], [2, 3]], [1, 2, 3, 4], 0, 24),
    ]

    for _ in range(18):
        n = rng.randint(0, 6)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append([i, j])
        xor_values = [rng.randint(0, 7) for _ in range(n)]
        target_xor = rng.randint(0, 7)
        rank_limit = rng.randint(0, math.factorial(n))
        tuples.append((n, edges, xor_values, target_xor, rank_limit))

    return tuples

def gen_large(rng):
    import math

    tuples = []
    for _ in range(3):
        n = 20
        order = list(range(n))
        rng.shuffle(order)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.08:
                    edges.append([order[i], order[j]])
        xor_values = [rng.randint(0, 255) for _ in range(n)]
        target_xor = rng.randint(0, 255)
        rank_limit = rng.randrange(0, math.factorial(n) + 1)
        tuples.append((n, edges, xor_values, target_xor, rank_limit))
    return tuples
