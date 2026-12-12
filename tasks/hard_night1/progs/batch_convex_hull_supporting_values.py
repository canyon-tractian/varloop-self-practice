SPEC = '''
batch_convex_hull_supporting_values(points, queries)

Given a nonempty list of 2D integer points and a list of 2D integer query vectors, return a list with one integer for each query, in the same order. For query vector q, the answer is the maximum value of dot(p, q) over all points p, where dot((x, y), (dx, dy)) = x*dx + y*dy. If several points attain the maximum, return the same value once.

Rules:
- points is a list of [x, y] pairs of integers. It is nonempty.
- queries is a list of [dx, dy] pairs of integers. It may be empty. A query vector may be [0, 0]; its answer is 0.
- Coordinates and query components are integers with absolute value at most 10^9.
- Return a list of integers, one per query, in query order.
- The solution must handle len(points) up to 200000 and len(queries) up to 200000 within about one second for the largest generated inputs.

Worked example:
points = [[1, 2], [3, 4], [2, 5], [0, 1]]
queries = [[1, 0], [0, 1], [1, 1]]
return [3, 5, 7]
'''

ENTRY = "batch_convex_hull_supporting_values"

def brute(points, queries):
    answers = []
    for q in queries:
        dx, dy = q
        best = None
        for p in points:
            x, y = p
            value = x * dx + y * dy
            if best is None or value > best:
                best = value
        answers.append(best)
    return answers

def gen_small(rng):
    cases = [
        ([[0, 0]], [[1, 2]]),
        ([[5, -3]], [[0, 0], [2, -1]]),
        ([[1, 2], [3, 4], [2, 5], [0, 1]], [[1, 0], [0, 1], [1, 1]]),
        ([[1, 2], [3, 4], [2, 5], [0, 1]], []),
        ([[1, 2], [3, 4], [2, 5], [0, 1]], [[0, 0]]),
        ([[2, 2], [2, 2], [2, 2]], [[1, 1], [-1, -1]]),
        ([[0, 0], [1, 1], [2, 2], [3, 3]], [[1, -1], [1, 1], [0, 1]]),
        ([[1, 0], [-1, 0], [0, 1], [0, -1]], [[1, 0], [-1, 0], [0, 1], [0, -1]]),
        ([[1, 2], [2, 1], [0, 0]], [[1, 1]]),
        ([[10**9, 10**9], [-10**9, -10**9], [0, 0]], [[1, 1], [1, -1]]),
        ([[10**9, -10**9], [-10**9, 10**9]], [[1, 1]]),
        ([[0, 5], [5, 0], [-5, 0], [0, -5], [3, 3]], [[1, 1], [1, -1], [-1, 1], [-1, -1]]),
        ([[1, 1], [1, -1], [-1, 1], [-1, -1]], [[1, 1], [1, -1], [-1, 1], [-1, -1]]),
        ([[5, 0], [0, 5], [-5, 0], [0, -5]], [[1, 1], [-1, 1], [-1, -1], [1, -1]]),
        ([[2, 3], [4, 1], [1, 4], [3, 2]], [[1, 1], [1, -1], [-1, 1], [-1, -1]]),
        ([[0, 0], [4, 0], [4, 4], [0, 4]], [[1, 0], [0, 1], [1, 1], [-1, 1]]),
        ([[7, 7], [-7, 7], [-7, -7], [7, -7]], [[1, 1], [-1, 1], [-1, -1], [1, -1]]),
        ([[3, 0], [0, 4], [-3, 0], [0, -4]], [[3, 4], [4, 3], [-3, 4]]),
        ([[1, 0], [0, 1], [-1, 0], [0, -1]], [[2, 2], [2, -2], [-2, 2], [-2, -2]]),
        ([[1, 2], [2, 1], [3, 0], [0, 3]], [[1, 1], [1, -1], [-1, 1], [-1, -1]]),
        ([[5, 5], [5, -5], [-5, 5], [-5, -5]], [[10**9, 10**9], [10**9, -10**9]]),
        ([[0, 1], [1, 0], [0, -1], [-1, 0]], [[1, 1], [-1, 1], [-1, -1], [1, -1]]),
        ([[2, 0], [0, 2], [-2, 0], [0, -2]], [[1, 1], [-1, 1], [-1, -1], [1, -1]]),
        ([[1, 1], [2, 2], [3, 3], [4, 4]], [[1, -1], [1, 1]]),
        ([[1, 0], [0, 1], [-1, 0], [0, -1], [2, 2]], [[1, 1]]),
        ([[4, 1], [1, 4], [-1, -1], [-4, -1]], [[1, 1], [-1, -1], [1, -1], [-1, 1]]),
    ]
    for _ in range(12):
        n = rng.randint(1, 6)
        points = [[rng.randint(-5, 5), rng.randint(-5, 5)] for _ in range(n)]
        m = rng.randint(0, 5)
        queries = [[rng.randint(-3, 3), rng.randint(-3, 3)] for _ in range(m)]
        cases.append((points, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        points = [[rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)] for _ in range(200000)]
        queries = [[rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)] for _ in range(200000)]
        cases.append((points, queries))
    return cases
