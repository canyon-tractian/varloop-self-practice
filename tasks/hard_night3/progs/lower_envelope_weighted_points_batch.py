SPEC = '''
lower_envelope_weighted_points_batch(points, queries)

points is a list of n [x_i, w_i] pairs, where x_i is an integer coordinate and w_i is a positive integer weight.
queries is a list of m integer query coordinates.

For each query q, compute c_i(q) = w_i + abs(q - x_i) for every point i.
Return a list of length m containing [value, index] for each query, where value is min_i c_i(q) and index is the 0-based index of a minimizing point.
If several points minimize, choose the smallest index.

Limits: 1 <= n <= 200000, 0 <= m <= 200000, -10^9 <= x_i, q <= 10^9, 1 <= w_i <= 10^9.
The solution must handle the largest sizes in about a second.

Worked example:
points = [[0, 5], [10, 5]]
queries = [5]
returns [[10, 0]]
because both points cost 5 + abs(5 - 0) = 10 and 5 + abs(5 - 10) = 10, and index 0 wins the tie.
'''

ENTRY = "lower_envelope_weighted_points_batch"

def brute(points, queries):
    result = []
    for q in queries:
        best = None
        best_index = None
        for i, pair in enumerate(points):
            x, w = pair
            cost = w + abs(q - x)
            if best is None or cost < best or (cost == best and i < best_index):
                best = cost
                best_index = i
        result.append([best, best_index])
    return result

def gen_small(rng):
    cases = [
        ([[0, 1]], []),
        ([[0, 1]], [0]),
        ([[0, 5], [10, 5]], [5]),
        ([[0, 5], [10, 5]], [5, 5]),
        ([[-5, 3], [5, 3]], [0]),
        ([[0, 10], [0, 1]], [0]),
        ([[0, 10], [0, 1]], [100]),
        ([[-1000000000, 1], [1000000000, 1]], [0]),
        ([[1, 2], [2, 3], [3, 4]], [1, 2, 3, 100]),
        ([[5, 7]], [-1000000000, 1000000000]),
        ([[0, 100], [1, 1], [2, 100]], [1]),
        ([[0, 1], [2, 1], [4, 1]], [1, 3]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 5)
        m = rng.randint(0, 5)
        points = [[rng.randint(-20, 20), rng.randint(1, 20)] for _ in range(n)]
        queries = [rng.randint(-30, 30) for _ in range(m)]
        cases.append((points, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 200000
        points = [[rng.randint(-1000000000, 1000000000), rng.randint(1, 1000000000)] for _ in range(n)]
        queries = [rng.randint(-1000000000, 1000000000) for _ in range(m)]
        cases.append((points, queries))
    return cases
