import itertools

SPEC = '''
bottleneck_cycle_spanning_tree_choice(n, edges, k)

You are given a complete weighted graph on vertices 0, 1, ..., n-1. Every unordered pair {i, j}, i < j, has exactly one edge. The list `edges` contains each edge once as `(i, j, w)` with `i < j` and `w` a nonempty string. Weights are compared lexicographically using Python string ordering.

For a simple cycle, the bottleneck edge is the edge whose weight is lexicographically largest among the cycle edges; its weight is the bottleneck value of the cycle.

Return the lexicographically smallest bottleneck value among all simple cycles whose bottleneck value is at most `k`. If no such cycle exists, return `None`.

Input limits: 0 <= n <= 1000; each weight and `k` is a string of length 1 to 16 over lowercase letters; `edges` contains exactly n*(n-1)/2 edges. The three largest test cases must be handled in about one second.

Worked example:
n = 3
edges = [(0, 1, "a"), (1, 2, "b"), (0, 2, "b")]
k = "b"

The only simple cycle is 0 -> 1 -> 2 -> 0. Its edge weights are "a", "b", "b", so its bottleneck value is "b". Since "b" <= "b", the function returns "b".
'''

ENTRY = "bottleneck_cycle_spanning_tree_choice"


def brute(n, edges, k):
    if n < 3:
        return None

    adj = {}
    for u, v, w in edges:
        if u > v:
            u, v = v, u
        adj[(u, v)] = w

    best = None
    for perm in itertools.permutations(range(1, n)):
        cyc = (0,) + perm
        weights = []
        ok = True
        for i in range(len(cyc)):
            a = cyc[i]
            b = cyc[(i + 1) % len(cyc)]
            key = (a, b) if a < b else (b, a)
            w = adj.get(key)
            if w is None:
                ok = False
                break
            weights.append(w)
        if not ok:
            continue
        bottleneck = max(weights)
        if bottleneck <= k:
            if best is None or bottleneck < best:
                best = bottleneck
    return best


def gen_small(rng):
    cases = []
    cases.append((0, [], "a"))
    cases.append((1, [], "a"))
    cases.append((2, [(0, 1, "m")], "z"))
    cases.append((3, [(0, 1, "a"), (1, 2, "b"), (0, 2, "c")], "a"))
    cases.append((3, [(0, 1, "a"), (1, 2, "b"), (0, 2, "b")], "b"))
    cases.append((3, [(0, 1, "a"), (1, 2, "a"), (0, 2, "a")], "a"))
    cases.append((3, [(0, 1, "b"), (1, 2, "b"), (0, 2, "b")], "a"))
    cases.append((3, [(0, 1, "a"), (1, 2, "a"), (0, 2, "a")], "z"))
    cases.append((4, [(i, j, "m") for i in range(4) for j in range(i + 1, 4)], "m"))
    cases.append((4, [(0, 1, "a"), (0, 2, "b"), (0, 3, "c"),
                      (1, 2, "b"), (1, 3, "c"), (2, 3, "a")], "b"))

    while len(cases) < 30:
        n = rng.choice([0, 1, 2, 3, 4, 5])
        weights = ["a", "b", "c"]
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                edges.append((i, j, rng.choice(weights)))
        k = rng.choice(["a", "b", "c", "d"])
        cases.append((n, edges, k))

    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        weights = ["a", "b", "c", "d"]
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                edges.append((i, j, rng.choice(weights)))
        k = rng.choice(["a", "b", "c", "d", "e"])
        cases.append((n, edges, k))
    return cases
