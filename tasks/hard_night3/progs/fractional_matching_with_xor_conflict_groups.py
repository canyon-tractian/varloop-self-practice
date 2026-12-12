SPEC = '''
fractional_matching_with_xor_conflict_groups(n, edges, slots, xor_values)

Return the maximum total weight of a matching in the graph defined by `edges`, subject to xor-conflict rules inside each time slot.

Arguments:
- `n`: number of vertices, indexed `0 .. n-1`.
- `edges`: list of `(u, v, weight)` with `0 <= u < v < n`. Edges are undirected. Every edge connects two vertices in the same slot. `weight` is a finite float.
- `slots`: list of lists of vertex indices. Every vertex appears in exactly one slot; slots may be empty.
- `xor_values`: list of `n` integers.

Rules:
- Inside one slot, vertices whose `xor_values` are equal form a conflict group.
- An edge is forbidden if its two endpoints are in the same conflict group of their slot, i.e. `xor_values[u] == xor_values[v]`.
- A matching is a set of allowed edges with no shared vertex.
- Maximize the sum of edge weights. The empty matching is always allowed, so the answer is at least `0.0`.
- Return a float.

Input size limits: `n <= 120`, `len(slots) <= 4`, `len(edges) <= 600`, `0 <= xor_values[i] < 2**31`, and weights are finite floats. A correct solution must handle the largest inputs in about one second.

Worked example:
`fractional_matching_with_xor_conflict_groups(4, [(0, 1, 5.0), (2, 3, 7.0), (0, 2, 100.0)], [[0, 1, 2, 3]], [1, 2, 3, 4])`
returns `100.0`, because edge `(0, 2)` is allowed and gives weight `100.0`, better than `(0, 1) + (2, 3)` with weight `12.0`.
'''

ENTRY = "fractional_matching_with_xor_conflict_groups"

def brute(n, edges, slots, xor_values):
    slot_of = [-1] * n
    for si, slot in enumerate(slots):
        for v in slot:
            slot_of[v] = si

    allowed = []
    for u, v, weight in edges:
        if slot_of[u] != slot_of[v]:
            continue
        if xor_values[u] == xor_values[v]:
            continue
        allowed.append((u, v, weight))

    best = 0.0
    m = len(allowed)
    for mask in range(1, 1 << m):
        used = [False] * n
        total = 0.0
        ok = True
        for i in range(m):
            if (mask >> i) & 1:
                u, v, weight = allowed[i]
                if used[u] or used[v]:
                    ok = False
                    break
                used[u] = True
                used[v] = True
                total += weight
        if ok and total > best:
            best = total
    return best

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [], [[0]], [5]),
        (2, [(0, 1, 3.0)], [[0, 1]], [1, 2]),
        (2, [(0, 1, 3.0)], [[0, 1]], [1, 1]),
        (3, [(0, 1, 1.0), (1, 2, 2.0), (0, 2, 10.0)], [[0, 1, 2]], [1, 2, 3]),
        (4, [(0, 1, 5.0), (2, 3, 7.0)], [[0, 1, 2, 3]], [1, 2, 3, 4]),
        (4, [(0, 1, 5.0), (0, 2, 9.0), (1, 2, 8.0)], [[0, 1, 2, 3]], [1, 2, 3, 4]),
        (4, [(0, 1, 5.0), (2, 3, 7.0), (0, 2, 100.0)], [[0, 1, 2, 3]], [1, 2, 3, 4]),
        (4, [(0, 1, 5.0), (2, 3, 5.0)], [[0, 1, 2, 3]], [1, 2, 3, 4]),
        (2, [(0, 1, 1e9)], [[0, 1]], [0, 1]),
        (2, [(0, 1, -5.0)], [[0, 1]], [0, 1]),
        (2, [(0, 1, 2.0)], [[0, 1]], [2 ** 31 - 1, 2 ** 31]),
        (4, [(0, 1, 1.0), (2, 3, 2.0)], [[0, 1], [2, 3]], [1, 2, 3, 4]),
        (4, [(0, 1, 10.0), (2, 3, 20.0)], [[0, 1, 2, 3]], [7, 7, 8, 8]),
        (3, [(0, 1, 1.0), (0, 2, 2.0), (1, 2, 3.0)], [[0, 1, 2]], [5, 5, 5]),
        (4, [(0, 1, 1.0), (0, 2, 2.0), (1, 2, 3.0), (0, 3, 4.0)], [[0, 1, 2, 3]], [5, 5, 5, 9]),
        (4, [(0, 1, 10.0), (2, 3, 20.0)], [[0, 1], [2, 3]], [5, 5, 6, 6]),
    ]

    while len(cases) < 30:
        n = rng.randint(0, 6)
        k = rng.randint(1, 2)
        slots = [[] for _ in range(k)]
        for v in range(n):
            slots[rng.randrange(k)].append(v)
        slot_of = [-1] * n
        for si, slot in enumerate(slots):
            for v in slot:
                slot_of[v] = si
        xor = [rng.randint(0, 2) for _ in range(n)]
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if slot_of[u] != slot_of[v]:
                    continue
                if rng.random() < 0.35:
                    edges.append((u, v, float(rng.choice([0.0, 1.0, 2.0, 5.0, 10.0]))))
        cases.append((n, edges, slots, xor))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        slots = [list(range(30 * i, 30 * (i + 1))) for i in range(4)]
        xor = [rng.randint(0, 1) for _ in range(n)]
        edges = []
        for slot in slots:
            for i in range(len(slot)):
                for j in range(i + 1, len(slot)):
                    if rng.random() < 0.2:
                        edges.append((slot[i], slot[j], 0.0))
        cases.append((n, edges, slots, xor))
    return cases
