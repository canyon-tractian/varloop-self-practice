import itertools

SPEC = '''
subtree_xor_orbit_count_by_period(n, par, w, p)

Input:
- n is a positive integer.
- par is a list of length n. par[0] == -1. For every i > 0, 0 <= par[i] < i. Thus vertex 0 is the root and every vertex has exactly one parent.
- w is a list of length n of nonnegative integers, the xor weights of vertices.
- p is a positive integer, the period.

A rooted relabeling is a permutation pi of range(n) such that:
- pi(0) == 0;
- for every vertex v, the set {pi(c) for c in children(v)} equals children(pi(v));
- for every vertex v, w[pi(v)] % p == w[v] % p.

Two vertices u and v are equivalent when there exists a rooted relabeling pi with pi(u) == v. Return the number of equivalence classes, i.e. the number of vertex orbits.

Input size limits:
- 1 <= n <= 20000.
- 0 <= w[i] < 10^9.
- 1 <= p <= 10^9.
- The solution must handle the largest inputs in about one second.

Worked example:
subtree_xor_orbit_count_by_period(3, [-1, 0, 0], [0, 1, 1], 2) == 2
'''

ENTRY = "subtree_xor_orbit_count_by_period"

def brute(n, par, w, p):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[par[i]].append(i)

    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for perm in itertools.permutations(range(n)):
        if perm[0] != 0:
            continue
        valid = True
        for v in range(n):
            if {perm[c] for c in children[v]} != set(children[perm[v]]):
                valid = False
                break
        if not valid:
            continue
        for v in range(n):
            if w[perm[v]] % p != w[v] % p:
                valid = False
                break
        if not valid:
            continue
        for v in range(n):
            union(v, perm[v])

    return len({find(i) for i in range(n)})

def gen_small(rng):
    return [
        (1, [-1], [0], 1),
        (1, [-1], [123], 7),
        (2, [-1, 0], [0, 0], 1),
        (2, [-1, 0], [5, 5], 3),
        (3, [-1, 0, 0], [1, 2, 3], 4),
        (3, [-1, 0, 1], [9, 9, 9], 2),
        (4, [-1, 0, 0, 0], [1, 2, 3, 4], 5),
        (4, [-1, 0, 1, 2], [0, 0, 0, 0], 1),
        (4, [-1, 0, 1, 1], [3, 3, 3, 3], 2),
        (5, [-1, 0, 0, 1, 1], [1, 2, 3, 4, 5], 3),
        (5, [-1, 0, 1, 2, 2], [0, 0, 0, 0, 0], 1),
        (5, [-1, 0, 0, 0, 0], [8, 8, 8, 8, 8], 4),
        (6, [-1, 0, 0, 1, 1, 2], [1, 2, 3, 4, 5, 6], 2),
        (6, [-1, 0, 1, 2, 3, 4], [0, 0, 0, 0, 0, 0], 1),
        (6, [-1, 0, 0, 1, 2, 3], [7, 7, 7, 7, 7, 7], 3),
        (6, [-1, 0, 1, 1, 2, 2], [2, 2, 2, 2, 2, 2], 5),
        (6, [-1, 0, 0, 1, 1, 2], [0, 1, 0, 1, 0, 1], 2),
        (6, [-1, 0, 1, 2, 3, 4], [5, 5, 5, 5, 5, 5], 1),
        (6, [-1, 0, 0, 1, 2, 3], [9, 9, 9, 9, 9, 9], 6),
        (6, [-1, 0, 1, 1, 2, 2], [1, 1, 2, 2, 3, 3], 2),
        (6, [-1, 0, 0, 1, 2, 3], [4, 4, 4, 4, 4, 4], 7),
        (6, [-1, 0, 1, 2, 3, 4], [0, 1, 0, 1, 0, 1], 2),
        (6, [-1, 0, 0, 1, 1, 2], [3, 3, 3, 3, 3, 3], 2),
        (6, [-1, 0, 1, 1, 2, 2], [0, 0, 1, 1, 0, 0], 2),
        (6, [-1, 0, 0, 1, 2, 3], [2, 2, 2, 2, 2, 2], 2),
        (6, [-1, 0, 1, 2, 3, 4], [1, 2, 3, 4, 5, 6], 3),
        (6, [-1, 0, 0, 1, 2, 3], [0, 0, 0, 0, 0, 0], 5),
        (6, [-1, 0, 1, 1, 2, 2], [5, 5, 5, 5, 5, 5], 1),
        (6, [-1, 0, 0, 1, 2, 3], [6, 6, 6, 6, 6, 6], 4),
        (6, [-1, 0, 1, 2, 3, 4], [2, 2, 2, 2, 2, 2], 2),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 20000
        par = [-1]
        for i in range(1, n):
            par.append(rng.randrange(i))
        w = [rng.randrange(0, 10 ** 9) for _ in range(n)]
        p = rng.choice([1, 2, 3, 7, 10 ** 9])
        out.append((n, par, w, p))
    return out
