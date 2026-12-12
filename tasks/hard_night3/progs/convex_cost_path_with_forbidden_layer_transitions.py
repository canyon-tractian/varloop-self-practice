SPEC = '''
convex_cost_path_with_forbidden_layer_transitions(layer_sizes, forbidden)

Layered graph problem.

Input:
- layer_sizes: list of integers. layer_sizes[i] is the number of nodes in layer i. Layers are numbered 0, 1, ..., len(layer_sizes)-1.
- forbidden: list of triples (i, j, k), where 0 <= i < len(layer_sizes)-1, 0 <= j < layer_sizes[i], 0 <= k < layer_sizes[i+1]. Triple (i, j, k) means the edge from node j in layer i to node k in layer i+1 is forbidden.

Source is node 0 in layer 0. Sink is node 0 in the last layer. Edges go only from layer i to layer i+1.

Cost of an allowed edge from node j in layer i to node k in layer i+1:
    (k - j) ** 2 + i * j + (i + 1) * k

Return the minimum total cost of a source-to-sink path, or None if no path exists.

Rules:
- All costs are integers.
- If len(layer_sizes) == 1, return 0.
- The path must start at node 0 of layer 0 and end at node 0 of the last layer.
- Forbidden edges may not be used.
- Input size limits: len(layer_sizes) is at most 251, every layer size is at most 251, and len(forbidden) is at most 1000. The largest inputs have about 15.8 million possible edges and must be handled in about a second.

Worked example:
    layer_sizes = [2, 2, 2]
    forbidden = [(0, 0, 0)]
    returns 4
    Explanation: the only valid first edge from node 0 is 0 -> 1, costing (1 - 0) ** 2 + 0 * 0 + 1 * 1 = 2. From node 1 in layer 1 to sink node 0 in layer 2, costing (0 - 1) ** 2 + 1 * 1 + 2 * 0 = 2. Total cost is 4.
'''

ENTRY = "convex_cost_path_with_forbidden_layer_transitions"

def brute(layer_sizes, forbidden):
    forbidden_set = set(forbidden)
    m = len(layer_sizes)
    if m == 1:
        return 0

    def edge_cost(i, j, k):
        return (k - j) ** 2 + i * j + (i + 1) * k

    best = [None]

    def rec(i, j, acc):
        if i == m - 1:
            if j == 0:
                if best[0] is None or acc < best[0]:
                    best[0] = acc
            return
        for k in range(layer_sizes[i + 1]):
            if (i, j, k) in forbidden_set:
                continue
            rec(i + 1, k, acc + edge_cost(i, j, k))

    rec(0, 0, 0)
    return best[0]

def gen_small(rng):
    cases = [
        ([1], []),
        ([1, 1], []),
        ([2, 2], []),
        ([2, 2], [(0, 0, 0)]),
        ([2, 2, 2], [(0, 0, 0)]),
        ([2, 2, 2], [(0, 0, 1), (1, 0, 0)]),
        ([3, 2], [(0, 0, 0), (0, 1, 0), (0, 2, 0)]),
        ([2, 3], [(0, 0, 0)]),
        ([3, 3, 2], [(0, 0, 0), (1, 0, 0)]),
        ([2, 2, 2, 2], [(0, 0, 0), (1, 1, 0)]),
        ([1, 2, 1], []),
        ([2, 1, 2], [(0, 0, 0)]),
    ]
    while len(cases) < 25:
        m = rng.randint(1, 4)
        layer_sizes = [rng.randint(1, 3) for _ in range(m)]
        forbidden = []
        seen = set()
        for i in range(m - 1):
            for _ in range(rng.randint(0, 2)):
                j = rng.randrange(layer_sizes[i])
                k = rng.randrange(layer_sizes[i + 1])
                t = (i, j, k)
                if t not in seen:
                    seen.add(t)
                    forbidden.append(t)
        cases.append((layer_sizes, forbidden))
    return cases

def gen_large(rng):
    out = []
    for _ in range(3):
        m = 251
        layer_sizes = [251] * m
        forbidden = []
        seen = set()
        while len(forbidden) < 300:
            i = rng.randrange(m - 1)
            j = rng.randrange(251)
            k = rng.randrange(251)
            t = (i, j, k)
            if t not in seen:
                seen.add(t)
                forbidden.append(t)
        out.append((layer_sizes, forbidden))
    return out
