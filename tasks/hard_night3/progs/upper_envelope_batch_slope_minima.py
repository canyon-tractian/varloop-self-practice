SPEC = '''
upper_envelope_batch_slope_minima(lines, queries)

lines is a list of [slope, intercept] integer pairs.
queries is a list of [x, y] integer pairs, sorted by x in nondecreasing order.
No three lines are concurrent. Lines with equal slopes may exist; for a fixed x, only the line with the largest intercept among equal-slope lines can attain the maximum.

For each query (x, y), compute
    M = max over all lines of (slope * x + intercept).
If M < y, append None. Otherwise append the minimum slope among all lines whose value at x equals M.

Return a list of the same length as queries, containing either an integer slope or None.

Input size limits: the number of lines and the number of queries are each at most 20000. Coordinates are integers with absolute value at most 10^9. The solution must handle the largest sizes in about a second.

Worked example:
    lines = [[1, 2], [2, 0]]
    queries = [[0, 3], [2, 2]]
    For x = 0, values are 2 and 0, so M = 2 < 3 and the result is None.
    For x = 2, values are 4 and 4, so M = 4 >= 2 and the minimum slope among attaining lines is 1.
    Return [None, 1].
'''

ENTRY = "upper_envelope_batch_slope_minima"

def brute(lines, queries):
    result = []
    for x, y in queries:
        best = None
        best_slope = None
        for slope, intercept in lines:
            value = slope * x + intercept
            if best is None or value > best:
                best = value
                best_slope = slope
            elif value == best and slope < best_slope:
                best_slope = slope
        if best is None or best < y:
            result.append(None)
        else:
            result.append(best_slope)
    return result

def gen_small(rng):
    return [
        ([], []),
        ([], [[0, 0]]),
        ([[1, 2]], []),
        ([[1, 2]], [[3, 5]]),
        ([[1, 2]], [[3, 6]]),
        ([[1, 2], [1, 5]], [[3, 8]]),
        ([[1, 2], [1, 5]], [[3, 7]]),
        ([[1, 2], [2, 0]], [[0, 0]]),
        ([[1, 2], [2, 0]], [[2, 2]]),
        ([[1, 2], [2, 0]], [[2, 5]]),
        ([[-1, 10], [1, 0]], [[0, 10]]),
        ([[-1, 10], [1, 0]], [[5, 5]]),
        ([[-2, 0], [0, 5], [2, 0]], [[0, 5]]),
        ([[-2, 0], [0, 5], [2, 0]], [[1, 4]]),
        ([[-2, 0], [0, 5], [2, 0]], [[1, 6]]),
        ([[3, -100], [-3, 100]], [[0, 0]]),
        ([[3, -100], [-3, 100]], [[10, 0]]),
        ([[3, -100], [-3, 100]], [[20, -40]]),
        ([[5, 0], [-5, 0], [0, -10]], [[0, 0]]),
        ([[5, 0], [-5, 0], [0, -10]], [[0, 1]]),
        ([[0, 0], [0, 1], [0, 2]], [[7, 2]]),
        ([[0, 0], [0, 1], [0, 2]], [[7, 3]]),
        ([[1, 0], [2, -10], [3, -30]], [[10, 0]]),
        ([[1, 0], [2, -10], [3, -30]], [[10, 11]]),
        ([[1, 0], [2, -10], [3, -30]], [[5, 5]]),
        ([[1, 0], [2, -10], [3, -30]], [[20, 10]]),
        ([[1, 0], [2, -10], [3, -30]], [[20, 31]]),
        ([[-1, 100], [0, 0], [1, -100]], [[0, 0]]),
        ([[-1, 100], [0, 0], [1, -100]], [[100, 0]]),
        ([[-1, 100], [0, 0], [1, -100]], [[100, 1]]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        q = 20000
        lines = [[m, m * m] for m in range(1, n + 1)]
        xs = sorted(rng.randint(-50, 50) for _ in range(q))
        queries = [[x, rng.randint(-10 ** 9, 10 ** 9)] for x in xs]
        cases.append((lines, queries))
    return cases
