SPEC = '''
kth_lex_topological_ordering(n, edges, k)

Given a directed acyclic graph on vertices 0, 1, ..., n-1, where edges is a list of [u, v] meaning "u must come before v", return the kth lexicographic topological ordering of the vertices.

A topological ordering is a permutation of 0, ..., n-1 such that for every edge [u, v], position(u) < position(v). Two orderings are compared lexicographically by their vertex labels, from left to right. k is 1-based: k = 1 means the first ordering in lexicographic order, and k = (number of topological orderings) means the last one.

Return exactly a list of vertex labels.

Limits: 0 <= n <= 18, 0 <= len(edges) <= 80, and 1 <= k <= number of topological orderings. The largest inputs must be handled in about a second.

Worked example:
kth_lex_topological_ordering(3, [[0, 2]], 2)
returns [0, 2, 1].
The valid orderings are [0, 1, 2], [0, 2, 1], and [1, 0, 2].
'''

ENTRY = "kth_lex_topological_ordering"


def brute(n, edges, k):
    import itertools
    valid = []
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for i, v in enumerate(perm):
            pos[v] = i
        if all(pos[u] < pos[v] for u, v in edges):
            valid.append(list(perm))
    return valid[k - 1]


def gen_small(rng):
    import itertools
    tuples = [
        (0, [], 1),
        (1, [], 1),
        (2, [], 1),
        (2, [], 2),
        (3, [[0, 2]], 1),
        (3, [[0, 2]], 2),
        (3, [[0, 2]], 3),
        (3, [[0, 1], [1, 2]], 1),
        (3, [[0, 1], [0, 1], [1, 2]], 1),
        (4, [], 1),
        (4, [], 12),
        (4, [], 24),
        (4, [[0, 2], [1, 2], [2, 3]], 2),
        (5, [[0, 4], [1, 4], [2, 4], [3, 4]], 1),
        (5, [[0, 4], [1, 4], [2, 4], [3, 4]], 24),
    ]

    def count_orders(n, edges):
        count = 0
        for perm in itertools.permutations(range(n)):
            pos = [0] * n
            for i, v in enumerate(perm):
                pos[v] = i
            if all(pos[u] < pos[v] for u, v in edges):
                count += 1
        return count

    attempts = 0
    while len(tuples) < 30 and attempts < 500:
        attempts += 1
        n = rng.randint(0, 5)
        perm = list(range(n))
        rng.shuffle(perm)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    edges.append([perm[i], perm[j]])
        total = count_orders(n, edges)
        if total == 0:
            continue
        k = rng.randint(1, total)
        tuples.append((n, edges, k))
    return tuples


def gen_large(rng):
    tuples = []
    attempts = 0
    while len(tuples) < 3 and attempts < 200:
        attempts += 1
        n = 18
        perm = list(range(n))
        rng.shuffle(perm)
        possible = [(i, j) for i in range(n) for j in range(i + 1, n)]
        rng.shuffle(possible)
        edges = [[perm[i], perm[j]] for i, j in possible[:80]]

        pred = [[] for _ in range(n)]
        for u, v in edges:
            pred[v].append(u)

        size = 1 << n
        count = [0] * size
        count[0] = 1
        for mask in range(size):
            c = count[mask]
            if c == 0:
                continue
            for v in range(n):
                bit = 1 << v
                if mask & bit:
                    continue
                ok = True
                for p in pred[v]:
                    if not (mask >> p) & 1:
                        ok = False
                        break
                if ok:
                    count[mask | bit] += c
        total = count[size - 1]
        if total <= 1:
            continue
        tuples.append((n, edges, 1))
        tuples.append((n, edges, total // 2 + 1))
        tuples.append((n, edges, total))
    return tuples
