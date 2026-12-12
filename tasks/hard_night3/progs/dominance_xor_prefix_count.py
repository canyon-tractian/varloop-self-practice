SPEC = '''
dominance_xor_prefix_count(points, queries)

You are given a list `points` of `n` points, each written as `[x, y, w]`, and a list `queries` of `q` query points, each written as `[X, Y]`.

For each query `[X, Y]`, find all points `[x, y, w]` that are dominated by the query, meaning `x <= X` and `y <= Y`. Return the bitwise XOR of the weights `w` of those dominated points. If no point is dominated, return `0`.

Return a list of `q` integers, in the same order as `queries`.

Rules:
- Inclusive dominance: points exactly on the query boundary count.
- Duplicate points count separately.
- Weights are nonnegative integers.
- Coordinates are integers.
- The XOR of an empty set is `0`.
- Input sizes: `0 <= n <= 50000`, `0 <= q <= 50000`, coordinates in `[-10**9, 10**9]`, weights in `[0, 2**31 - 1]`.
- The solution must handle the largest inputs in about one second.

Worked example:
points = [[1, 2, 5], [2, 1, 3], [3, 3, 7]]
queries = [[2, 2], [1, 1], [3, 3]]
returns [6, 0, 1]
'''

ENTRY = "dominance_xor_prefix_count"

def brute(points, queries):
    answers = []
    for query in queries:
        qx, qy = query[0], query[1]
        acc = 0
        for point in points:
            x, y, w = point[0], point[1], point[2]
            if x <= qx and y <= qy:
                acc ^= w
        answers.append(acc)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [[0, 0]]),
        ([[0, 0, 5]], []),
        ([[0, 0, 5]], [[0, 0]]),
        ([[0, 0, 5]], [[-1, -1]]),
        ([[0, 0, 5]], [[0, -1]]),
        ([[0, 0, 5]], [[-1, 0]]),
        ([[1, 2, 3], [2, 1, 6]], [[2, 2]]),
        ([[1, 1, 1], [1, 1, 2], [1, 1, 3]], [[1, 1]]),
        ([[5, 5, 9], [5, 5, 9]], [[5, 5]]),
        ([[-10**9, -10**9, 10**9], [10**9, 10**9, 10**9]], [[-10**9, -10**9], [10**9, 10**9]]),
        ([[-5, -5, 7], [5, 5, 8]], [[-5, -5], [0, 0], [5, 5]]),
        ([[1, 1, 1], [1, 2, 2], [2, 1, 4], [2, 2, 8]], [[1, 1]]),
        ([[2, 2, 10], [2, 3, 20], [3, 2, 40]], [[2, 2]]),
        ([[2, 2, 10], [2, 3, 20], [3, 2, 40]], [[2, 3]]),
        ([[1, 1, 0], [1, 1, 5]], [[1, 1]]),
        ([[0, 0, 2**31 - 1]], [[0, 0]]),
        ([[1, 1, 4]], [[1, 1], [1, 1]]),
        ([[5, 5, 1]], [[4, 4]]),
        ([[5, 5, 1]], [[6, 6]]),
        ([[1, 1, 1], [1, 2, 2], [1, 3, 4]], [[1, 2]]),
        ([[1, 1, 1], [2, 1, 2], [3, 1, 4]], [[2, 1]]),
        ([[0, 0, 1], [1, 0, 2], [0, 1, 4], [1, 1, 8]], [[0, 0], [1, 0], [0, 1], [1, 1]]),
        ([[3, 4, 6], [4, 3, 12]], [[3, 3], [4, 4]]),
        ([[-2, -2, 3], [2, 2, 5]], [[-2, 2], [2, -2], [2, 2]]),
    ]
    for _ in range(8):
        n = rng.randint(0, 4)
        q = rng.randint(0, 4)
        points = [[rng.randint(-3, 3), rng.randint(-3, 3), rng.randint(0, 15)] for _ in range(n)]
        queries = [[rng.randint(-3, 3), rng.randint(-3, 3)] for _ in range(q)]
        cases.append((points, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        q = 50000
        points = [[rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9), rng.randint(0, 2**31 - 1)] for _ in range(n)]
        queries = [[rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)] for _ in range(q)]
        cases.append((points, queries))
    return cases
