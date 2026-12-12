SPEC = '''
lexicographic_poset_order_xor_cost(n, edges, weights)

Given a finite poset on elements 0..n-1 and xor weights on comparable pairs, find the lexicographically smallest topological order whose adjacent-pair xor cost is minimal.

Input:
- n: int, 0 <= n <= 5000.
- edges: list of two-element lists [i, j] representing comparable pairs i < j. Every comparable pair is listed exactly once.
- weights: list of nonnegative ints with the same length as edges, aligned with edges. Each weight is at most 2**31 - 1.

Cost of a topological order:
- XOR of the weights of adjacent pairs (order[k], order[k+1]) that are comparable, i.e. appear in edges.
- Adjacent pairs that are not comparable contribute 0.

Return:
- A tuple (cost, order), where cost is the minimal possible xor cost and order is the lexicographically smallest topological order achieving that cost.
- Lexicographic comparison is by list order.
- order must be a permutation of 0..n-1 and must respect every edge: if i < j then i appears before j.
- For n = 0, return (0, []).

Limits:
- n may be as large as 5000.
- weights may be as large as 2**31 - 1.
- A correct solution must handle the largest inputs in about one second.

Worked example:
n = 3
edges = [[0, 2]]
weights = [9]

Topological orders include [0, 1, 2] and [1, 0, 2].
For [0, 1, 2], the adjacent pairs (0, 1) and (1, 2) are not comparable, so the cost is 0.
For [1, 0, 2], the adjacent pair (0, 2) is comparable, so the cost is 9.
The minimal cost is 0, and the lexicographically smallest order achieving it is [0, 1, 2].
Return (0, [0, 1, 2]).
'''

ENTRY = "lexicographic_poset_order_xor_cost"

def brute(n, edges, weights):
    pairs = set(tuple(e) for e in edges)
    weight_map = {tuple(e): w for e, w in zip(edges, weights)}
    pred = [set() for _ in range(n)]
    for i, j in pairs:
        pred[j].add(i)

    used = [False] * n
    order = []
    best = [None, None]

    def rec():
        if len(order) == n:
            cost = 0
            for a, b in zip(order, order[1:]):
                if (a, b) in pairs:
                    cost ^= weight_map[(a, b)]
            cand = list(order)
            if best[0] is None or cost < best[0] or (cost == best[0] and cand < best[1]):
                best[0] = cost
                best[1] = cand
            return
        for v in range(n):
            if used[v]:
                continue
            if any(not used[p] for p in pred[v]):
                continue
            used[v] = True
            order.append(v)
            rec()
            order.pop()
            used[v] = False

    rec()
    return (best[0], best[1])

def gen_small(rng):
    tuples = [
        (0, [], []),
        (1, [], []),
        (2, [], []),
        (2, [(0, 1)], [7]),
        (3, [(0, 1), (1, 2), (0, 2)], [1, 2, 3]),
        (3, [(0, 2)], [9]),
        (3, [(0, 1), (0, 2)], [5, 6]),
        (3, [(1, 2)], [0]),
        (3, [(0, 1), (1, 2), (0, 2)], [2**31 - 1, 2**31 - 1, 2**31 - 1]),
        (4, [], []),
        (4, [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3), (0, 3)], [1, 2, 3, 4, 5, 6]),
        (4, [(0, 3), (1, 3)], [8, 4]),
        (4, [(0, 1), (0, 2), (0, 3)], [3, 5, 7]),
        (5, [], []),
        (5, [(0, 4)], [1]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (1, 3), (2, 4), (0, 3), (1, 4), (0, 4)], list(range(10))),
        (4, [(0, 2), (1, 3)], [4, 4]),
        (4, [(0, 1), (2, 3)], [2, 2]),
    ]

    for _ in range(22):
        n = rng.randint(0, 5)
        raw = [(i, j) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.25]
        adj = [set() for _ in range(n)]
        for i, j in raw:
            adj[i].add(j)
        reach = [set(adj[i]) for i in range(n)]
        for k in range(n):
            for i in range(n):
                if k in reach[i]:
                    reach[i] |= reach[k]
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if j in reach[i]]
        weights = [rng.randint(0, 2**16 - 1) for _ in edges]
        tuples.append((n, edges, weights))

    return tuples

def gen_large(rng):
    n = 5000

    antichain = (n, [], [])

    star_edges = [(i, n - 1) for i in range(n - 1)]
    star_weights = [rng.randint(0, 2**31 - 1) for _ in star_edges]
    star = (n, star_edges, star_weights)

    one_minimal_edges = [(0, j) for j in range(1, n)]
    one_minimal_weights = [rng.randint(0, 2**31 - 1) for _ in one_minimal_edges]
    one_minimal = (n, one_minimal_edges, one_minimal_weights)

    return [antichain, star, one_minimal]
