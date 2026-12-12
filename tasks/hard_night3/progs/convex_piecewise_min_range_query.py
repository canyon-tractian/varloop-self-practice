import random

SPEC = '''
convex_piecewise_min_range_query(lines, queries)

Given a nonempty list `lines` of linear functions `f_i(x) = slope_i * x + intercept_i`,
and a list `queries` of closed integer intervals `[left, right]` with `left <= right`,
compute the lower envelope of the lines: `L(x) = min(f_i(x) for all i)`.
For each query interval, find the minimum value of `L(x)` over `x` in that interval.
Return a list of floats, one per query, in the same order as `queries`.

Rules:
- `lines` is nonempty; each line is a two-element list `[slope, intercept]`.
- Each query is a two-element list `[left, right]` with `left <= right`.
- Slopes, intercepts, and query bounds are integers.
- The lower envelope is pointwise minimum of the given lines.
- The minimum over a closed interval is attained either at an endpoint or at a point where the active line changes.
- Return exactly one value per query, as a float.

Input size limits:
- `1 <= len(lines) <= 50000`
- `1 <= len(queries) <= 50000`
- `abs(slope), abs(intercept), abs(left), abs(right) <= 10**9`
- A correct solution must handle the largest sizes in about a second.

Worked example:
lines = [[1, 0], [-1, 4]]
queries = [[0, 10], [0, 1], [3, 10]]
returns [2.0, 0.0, -6.0]
'''

ENTRY = "convex_piecewise_min_range_query"


def brute(lines, queries):
    answers = []
    for left, right in queries:
        candidates = [left, right]
        for i in range(len(lines)):
            a1, b1 = lines[i]
            for j in range(i + 1, len(lines)):
                a2, b2 = lines[j]
                if a1 == a2:
                    continue
                x = (b2 - b1) / (a1 - a2)
                if left <= x <= right:
                    candidates.append(x)
        best = float("inf")
        for x in candidates:
            value = min(a * x + b for a, b in lines)
            if value < best:
                best = value
        answers.append(best)
    return answers


def gen_small(rng):
    cases = [
        ([[2, 1]], [[0, 10]]),
        ([[2, 1]], [[5, 5]]),
        ([[1, 0], [-1, 4]], [[0, 10]]),
        ([[1, 0], [-1, 4]], [[0, 1]]),
        ([[1, 0], [-1, 4]], [[3, 10]]),
        ([[1, 0], [-1, 4]], [[2, 2]]),
        ([[1, 0], [1, 5]], [[-10, 10]]),
        ([[1, 0], [1, 0]], [[-10, 10]]),
        ([[2, 3], [2, 1], [2, 2]], [[-5, 5]]),
        ([[0, 7], [1, -100]], [[-1000, 1000]]),
        ([[-2, 10], [3, -5], [0, 2]], [[-100, 100]]),
        ([[1, 100], [1, -100], [-1, 0]], [[0, 50]]),
        ([[1, 0], [-1, 0], [0, 5]], [[-10, 10]]),
        ([[5, -1000], [-5, -1000]], [[0, 100]]),
        ([[1, 0], [2, 0], [3, 0]], [[0, 10]]),
        ([[1, 0], [2, 0], [3, 0]], [[-10, 0]]),
        ([[1, 0], [-1, 0]], [[0, 0]]),
        ([[1, 0], [-1, 0]], [[-100, 100]]),
        ([[1, 0], [-1, 0]], [[-100, -50]]),
        ([[1, 0], [-1, 0]], [[50, 100]]),
    ]
    for _ in range(15):
        n = rng.randint(1, 4)
        q = rng.randint(1, 3)
        lines = [
            [rng.randint(-3, 3), rng.randint(-10, 10)]
            for _ in range(n)
        ]
        queries = []
        for _ in range(q):
            a = rng.randint(-20, 20)
            b = rng.randint(-20, 20)
            left, right = (a, b) if a <= b else (b, a)
            queries.append([left, right])
        cases.append((lines, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        q = 50000
        lines = [
            [rng.randint(-1000, 1000), rng.randint(-1000000, 1000000)]
            for _ in range(n)
        ]
        queries = []
        for _ in range(q):
            a = rng.randint(-1000, 1000)
            b = rng.randint(-1000, 1000)
            left, right = (a, b) if a <= b else (b, a)
            queries.append([left, right])
        cases.append((lines, queries))
    return cases
