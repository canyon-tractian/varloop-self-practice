import random

SPEC = '''
edge_colored_min_xor_cover(n, edges, required, parity_targets)

You are given an undirected graph with n vertices and m edges. Each edge is a tuple
(u, v, color, weight, parity), where:
- 0 <= u, v < n;
- color is a nonnegative integer;
- weight is a nonnegative integer;
- parity is a list of r bits, one bit per parity constraint.

The list required contains colors that must appear at least once in the chosen edge set.
The list parity_targets contains r bits.

Choose a subset S of edges such that:
1. For every color c in required, at least one edge in S has color c.
2. For every constraint j in [0, r), the xor of parity[j] over all edges in S equals parity_targets[j].

Return the minimum possible sum of weights of edges in S, or None if no such subset exists.
If several subsets have the same minimum weight, return that weight only.

Input size limits: n up to 1000, m up to 300, r up to 3, |required| up to 20,
weights up to 10^9, colors up to 10^9. The solution must handle the largest sizes
in about one second.

Worked example:
n = 2
edges = [(0, 1, 0, 5, [0]), (0, 1, 1, 3, [0]), (0, 1, 0, 7, [1])]
required = [0, 1]
parity_targets = [0]

The minimum valid choice is the color-0 edge of weight 5 and the color-1 edge of weight 3.
It covers both required colors and has parity xor [0]. Return 8.
'''

ENTRY = "edge_colored_min_xor_cover"


def brute(n, edges, required, parity_targets):
    m = len(edges)
    r = len(parity_targets)
    best = None
    for mask in range(1, 1 << m):
        colors = set()
        parity = [0] * r
        weight = 0
        for i in range(m):
            if (mask >> i) & 1:
                u, v, c, w, p = edges[i]
                colors.add(c)
                weight += w
                for j in range(r):
                    parity[j] ^= p[j]
        if all(c in colors for c in required) and parity == list(parity_targets):
            if best is None or weight < best:
                best = weight
    return best


def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [], [0], [0]),
        (1, [(0, 0, 0, 5, [0])], [0], [0]),
        (1, [(0, 0, 0, 5, [1])], [0], [0]),
        (1, [(0, 0, 0, 5, [1])], [0], [1]),
        (1, [(0, 0, 0, 3, [0]), (0, 0, 0, 4, [0])], [0], [0]),
        (1, [(0, 0, 0, 3, [0]), (0, 0, 0, 4, [1])], [0], [1]),
        (1, [(0, 0, 0, 5, [0]), (0, 0, 1, 7, [0])], [0, 1], [0]),
        (1, [(0, 0, 0, 5, [0]), (0, 0, 1, 5, [0])], [0, 1], [0]),
        (1, [(0, 0, 0, 1, [1]), (0, 0, 1, 1, [1])], [0, 1], [0]),
        (1, [(0, 0, 0, 1, [1]), (0, 0, 1, 1, [0])], [0, 1], [0]),
        (1, [(0, 0, 0, 2, [1, 0]), (0, 0, 1, 3, [1, 1])], [0, 1], [0, 1]),
        (1, [(0, 0, 0, 2, [1, 0]), (0, 0, 1, 3, [1, 1])], [0, 1], [1, 1]),
        (2, [(0, 1, 0, 4, [0, 1]), (1, 0, 1, 6, [1, 0]), (0, 1, 0, 9, [1, 1])], [0, 1], [1, 1]),
        (1, [(0, 0, 0, 0, [0])], [0], [0]),
        (1, [(0, 0, 0, 0, [1])], [0], [1]),
        (1, [(0, 0, 0, 0, [1])], [0], [0]),
        (1, [(0, 0, 0, 2, [0]), (0, 0, 0, 2, [1])], [0], [1]),
        (1, [(0, 0, 0, 2, [1]), (0, 0, 0, 2, [1])], [0], [0]),
        (1, [(0, 0, 0, 2, [1]), (0, 0, 0, 2, [1])], [0], [1]),
        (1, [(0, 0, 0, 1, [0]), (0, 0, 0, 2, [0]), (0, 0, 1, 3, [0])], [0, 1], [0]),
        (1, [(0, 0, 0, 1, [1]), (0, 0, 0, 2, [0]), (0, 0, 1, 3, [1])], [0, 1], [1]),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 3)
        m = rng.randint(0, 6)
        r = rng.randint(1, 2)
        colors = [0, 1, 2]
        required = [c for c in colors if rng.random() < 0.6]
        edges = []
        for _ in range(m):
            u = rng.randint(0, n - 1)
            v = rng.randint(0, n - 1)
            c = rng.choice(colors)
            w = rng.randint(0, 9)
            p = [rng.randint(0, 1) for _ in range(r)]
            edges.append((u, v, c, w, p))
        targets = [rng.randint(0, 1) for _ in range(r)]
        tuples.append((n, edges, required, targets))
    return tuples


def gen_large(rng):
    result = []
    for _ in range(3):
        n = 1000
        r = 1
        required = list(range(10))
        edges = []
        for i in range(300):
            u = i % n
            v = (i + 1) % n
            c = i % 10
            w = 1 + ((i * 37) % 97)
            p = [0]
            edges.append((u, v, c, w, p))
        result.append((n, edges, required, [0]))
    return result
