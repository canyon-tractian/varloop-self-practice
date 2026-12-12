SPEC = '''
convex_hull_trick_offline_extrema(lines, queries)

lines is a list of [a, b] pairs. Line i is y = a*x + b.
queries is a list of [s, x] pairs. For query j, consider exactly the lines whose slope a satisfies a <= s.
For each considered line, compute a*x + b at the query's x coordinate.
Return a list of length len(queries), in the original query order.
For query j, the returned element is the minimum of a*x + b over all lines with a <= s.
If no line qualifies for query j, return None for that element.
If several lines give the same minimum, return that common minimum value, not a line index.
Input limits: 0 <= len(lines), len(queries) <= 200000; a, b, s, and x are integers in [-1000000, 1000000].
The solution must handle the largest sizes in about a second.

Worked example:
lines = [[1, 5], [2, -3], [3, 10]]
queries = [[2, 1], [1, 0], [5, 10]]
returns [-1, 5, 15]
'''

ENTRY = "convex_hull_trick_offline_extrema"

def brute(lines, queries):
    result = []
    for query in queries:
        s, x = query
        best = None
        for line in lines:
            a, b = line
            if a <= s:
                value = a * x + b
                if best is None or value < best:
                    best = value
        result.append(best)
    return result

def gen_small(rng):
    base = [
        ([], []),
        ([], [[0, 0]]),
        ([[1, 2]], []),
        ([[1, 2]], [[0, 5]]),
        ([[1, 2]], [[1, 5]]),
        ([[1, 2], [1, 2]], [[1, 5]]),
        ([[1, 2], [1, 3]], [[1, 5]]),
        ([[1, 2], [2, -10]], [[2, 1]]),
        ([[1, 2], [2, -10]], [[1, 1]]),
        ([[0, 5], [1, -100]], [[0, 100]]),
        ([[-1, 0], [1, 0]], [[0, 10]]),
        ([[-1, 0], [1, 0]], [[0, -10]]),
        ([[2, -100], [1, 0]], [[1, 100]]),
        ([[2, -100], [1, 0]], [[2, 100]]),
        ([[1, 0], [2, -100]], [[2, 50]]),
        ([[1, 0], [2, -100]], [[2, 60]]),
        ([[3, 10], [1, 0]], [[2, 100]]),
        ([[3, 10], [1, 0]], [[3, 100]]),
        ([[-5, 100], [-1, 0], [5, -100]], [[0, 10]]),
        ([[-5, 100], [-1, 0], [5, -100]], [[0, -10]]),
        ([[-5, 100], [-1, 0], [5, -100]], [[10, 0]]),
        ([[1, 5], [2, -3], [3, 10]], [[2, 1], [1, 0], [5, 10]]),
        ([[1, 0]], [[0, 0], [1, 0], [2, 0]]),
        ([[1, 0], [2, 0]], [[1, 100], [2, 100]]),
        ([[1, 0], [2, -1000]], [[2, 1000]]),
        ([[-2, 7], [-1, -3], [0, 4], [1, -8]], [[-1, 3], [0, -2], [1, 4]]),
    ]
    result = list(base)
    while len(result) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        lines = [[rng.randint(-3, 3), rng.randint(-5, 5)] for _ in range(n)]
        queries = [[rng.randint(-3, 3), rng.randint(-5, 5)] for _ in range(m)]
        result.append((lines, queries))
    return result

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 200000
        m = 200000
        lines = [[rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)] for _ in range(n)]
        queries = [[rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)] for _ in range(m)]
        result.append((lines, queries))
    return result
