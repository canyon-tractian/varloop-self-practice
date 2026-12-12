SPEC = '''
color_separated_component_min_weight(colors, edge_weights)

You are given a path of n vertices v_1, ..., v_n. Vertex i has color colors[i], where colors[i] is an integer in {1, ..., m}. Edge i (between v_i and v_{i+1}, for i = 1, ..., n-1) has nonnegative integer weight edge_weights[i-1].

Partition the path into one or more nonempty consecutive components. A component is color-separated if no color appears more than once inside it. Edges that are not inside any component are cut edges; their weights are lost.

Return the minimum possible total weight of cut edges over all valid partitions.

Input size limits:
- 0 <= n <= 2000
- 1 <= m <= 12
- 1 <= colors[i] <= m
- 0 <= edge_weights[i] <= 10^9
- The solution must handle the largest sizes in about a second.

Worked example:
colors = [1, 2, 1]
edge_weights = [5, 7]
Valid partitions include [1] | [2, 1] with cut weight 5, [1, 2] | [1] with cut weight 7, and [1] | [2] | [1] with cut weight 12. The minimum is 5.
'''

ENTRY = "color_separated_component_min_weight"


def brute(colors, edge_weights):
    n = len(colors)
    if n <= 1:
        return 0

    best = None
    for mask in range(1 << (n - 1)):
        intervals = []
        start = 0
        for i in range(n - 1):
            if (mask >> i) & 1:
                intervals.append(list(range(start, i + 1)))
                start = i + 1
        intervals.append(list(range(start, n)))

        valid = True
        for interval in intervals:
            seen = set()
            for idx in interval:
                c = colors[idx]
                if c in seen:
                    valid = False
                    break
                seen.add(c)
            if not valid:
                break
        if not valid:
            continue

        cost = 0
        for i in range(n - 1):
            if (mask >> i) & 1:
                cost += edge_weights[i]
        if best is None or cost < best:
            best = cost

    return 0 if best is None else best


def gen_small(rng):
    cases = [
        ([], []),
        ([1], []),
        ([1, 1], [10 ** 9]),
        ([1, 2], [10 ** 9]),
        ([1, 2, 1], [5, 7]),
        ([1, 2, 1], [4, 4]),
        ([1, 2, 3, 1, 2, 3], [1, 2, 3, 4, 5]),
        ([1] * 6, [1] * 5),
        ([1, 2] * 4, [1] * 7),
        ([2, 1, 2, 1], [0, 0, 0]),
    ]
    for _ in range(35):
        n = rng.randint(0, 6)
        m = rng.randint(1, 3)
        colors = [rng.randint(1, m) for _ in range(n)]
        weights = [rng.randint(0, 20) for _ in range(n - 1)]
        cases.append((colors, weights))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        m = 12
        colors = [rng.randint(1, m) for _ in range(n)]
        weights = [rng.randint(1, 10 ** 9) for _ in range(n - 1)]
        cases.append((colors, weights))
    return cases
