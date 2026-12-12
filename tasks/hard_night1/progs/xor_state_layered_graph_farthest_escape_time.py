SPEC = '''
xor_state_layered_graph_farthest_escape_time(layers, edges, start, budget)

You are given a directed acyclic graph that is layered by time.

- `layers` is a nonempty list of lists of distinct integer node ids. Nodes in `layers[i]` are reached only from nodes in `layers[i - 1]`.
- `edges` is a list of tuples `(u, v, weight, mask)`. `u` appears in layer `i`, `v` appears in layer `i + 1`, `weight` is an integer from 1 to 9, and `mask` is an integer from 0 to 255. There is at most one edge between any ordered pair `(u, v)`.
- `start` is a node id in `layers[0]`.
- `budget` is a nonnegative integer. For a path, compute the bitwise XOR of the `mask` values of its edges. The path is valid only if that XOR has at most `budget` set bits.
- The escape nodes are all nodes in `layers[-1]`. The escape time of a path is the sum of the `weight` values of its edges.

Return the minimum escape time over all valid paths from `start` to any escape node. Return `0` if `start` is already in the final layer. Return `None` if no valid path exists.

Input limits: `1 <= len(layers) <= 3000`; each layer has 1 to 3 nodes; masks are 8-bit values; weights are 1 to 9; budget is 0 to 8. The largest inputs, with 3000 layers, 3 nodes per layer, and complete bipartite edges between consecutive layers, must be handled in about a second.

Worked example:

layers = [[1, 2], [3, 4]]
edges = [(1, 3, 2, 0b011), (1, 4, 5, 0b100), (2, 3, 3, 0b010), (2, 4, 1, 0b001)]
start = 1
budget = 1

The path 1 -> 3 has cost 2 but XOR mask 0b011, which has 2 set bits, so it is invalid. The path 1 -> 4 has cost 5 and XOR mask 0b100, which has 1 set bit, so it is valid. Return 5.
'''

ENTRY = "xor_state_layered_graph_farthest_escape_time"


def brute(layers, edges, start, budget):
    layer_index = {}
    for i, layer in enumerate(layers):
        for node in layer:
            layer_index[node] = i

    adjacency = {}
    for u, v, weight, mask in edges:
        adjacency.setdefault(u, []).append((v, weight, mask))

    last = len(layers) - 1
    if last == 0:
        return 0

    best = None

    def dfs(node, cost, xor_mask):
        nonlocal best
        if layer_index[node] == last:
            if xor_mask.bit_count() <= budget:
                if best is None or cost < best:
                    best = cost
            return
        for nxt, weight, mask in adjacency.get(node, []):
            dfs(nxt, cost + weight, xor_mask ^ mask)

    dfs(start, 0, 0)
    return best


def gen_small(rng):
    cases = [
        ([[1]], [], 1, 0),
        ([[1], [2]], [], 1, 0),
        ([[1], [2]], [(1, 2, 7, 0)], 1, 0),
        ([[1], [2]], [(1, 2, 7, 0b11)], 1, 1),
        ([[1], [2]], [(1, 2, 7, 0b11)], 1, 2),
        ([[1], [2]], [(1, 2, 3, 1)], 1, 0),
        ([[1], [2]], [(1, 2, 3, 255)], 1, 8),
        ([[1, 2], [3]], [(1, 3, 4, 0b1), (2, 3, 9, 0b1)], 1, 1),
        ([[1, 2], [3, 4]], [(1, 3, 5, 0b1), (1, 4, 5, 0b1), (2, 3, 9, 0b0), (2, 4, 9, 0b0)], 1, 1),
        ([[1, 2], [3, 4]], [(1, 3, 2, 0b011), (1, 4, 5, 0b100), (2, 3, 3, 0b010), (2, 4, 1, 0b001)], 1, 1),
        ([[1], [2], [3]], [(1, 2, 1, 0b1), (2, 3, 1, 0b1)], 1, 0),
        ([[1], [2], [3]], [(1, 2, 1, 0b1), (2, 3, 1, 0b2)], 1, 1),
        ([[1], [2], [3]], [(1, 2, 1, 0b1), (2, 3, 1, 0b2)], 1, 2),
        ([[1, 2], [3, 4], [5, 6]], [(1, 3, 1, 0b1), (1, 4, 2, 0b2), (2, 3, 3, 0b4), (2, 4, 4, 0b8), (3, 5, 1, 0b1), (3, 6, 2, 0b2), (4, 5, 3, 0b4), (4, 6, 4, 0b8)], 1, 3),
    ]

    while len(cases) < 25:
        layer_count = rng.randint(1, 4)
        layers = []
        node_id = 1
        for _ in range(layer_count):
            size = rng.randint(1, 3)
            layers.append(list(range(node_id, node_id + size)))
            node_id += size

        edges = []
        for i in range(layer_count - 1):
            for u in layers[i]:
                for v in layers[i + 1]:
                    if rng.random() < 0.6:
                        edges.append((u, v, rng.randint(1, 9), rng.randint(0, 7)))

        start = layers[0][rng.randrange(len(layers[0]))]
        budget = rng.randint(0, 3)
        cases.append((layers, edges, start, budget))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        layer_count = 3000
        layers = [[i * 3 + j for j in range(3)] for i in range(layer_count)]
        edges = []
        for i in range(layer_count - 1):
            for u in layers[i]:
                for v in layers[i + 1]:
                    edges.append((u, v, rng.randint(1, 9), rng.randint(0, 255)))
        start = layers[0][0]
        budget = rng.randint(2, 6)
        cases.append((layers, edges, start, budget))
    return cases
