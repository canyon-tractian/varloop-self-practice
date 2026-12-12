SPEC = '''
convex_hull_trick_batch_min_at_query_points(lines, queries)

You are given n line candidates and q query points. Line i is y = m_i * x + b_i, where m_i and b_i are integers. For each query x_j, compute the minimum value of any line at x_j and the 0-based index of a minimizing line.

Return value:
- If queries is empty, return [].
- If lines is empty, return [None] * len(queries).
- Otherwise return a list of length len(queries). Each element is [value, index], where value is the exact integer minimum line value at that query and index is the smallest line index attaining that minimum.

Rules:
- Lines are indexed from 0.
- If several lines attain the same minimal value at a query, return the smallest line index.
- Do not mutate the input lists.
- Input limits: 0 <= len(lines) <= 150000, 0 <= len(queries) <= 150000. Slopes, intercepts, and query points are integers in [-10^9, 10^9]. Line values may be larger than 64 bits; return exact integers.
- The solution must handle all three large tests in about one second total.

Worked example:
lines = [(1, 2), (-1, 10), (2, -5)]
queries = [3, 0]
At x = 3: line 0 gives 5, line 1 gives 7, line 2 gives 1, so the answer is [1, 2].
At x = 0: line 0 gives 2, line 1 gives 10, line 2 gives -5, so the answer is [-5, 2].
Return: [[1, 2], [-5, 2]]
'''

ENTRY = "convex_hull_trick_batch_min_at_query_points"

def brute(lines, queries):
    if not lines:
        return [None] * len(queries)
    answers = []
    for x in queries:
        best_value = None
        best_index = None
        for i, (m, b) in enumerate(lines):
            value = m * x + b
            if best_value is None or value < best_value:
                best_value = value
                best_index = i
        answers.append([best_value, best_index])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [0, 5]),
        ([(1, 2)], []),
        ([(1, 2)], [0, 10, -10]),
        ([(1, 2), (1, 2)], [5]),
        ([(2, 0), (-1, 10)], [3]),
        ([(1, 0), (-1, 4)], [2]),
        ([(0, 7), (5, -3)], [100]),
        ([(-3, 100), (2, -50)], [10]),
        ([(10**6, 10**6), (-10**6, -10**6)], [10**6]),
        ([(1, 100), (1, 50), (1, 75)], [0]),
        ([(1, 0), (2, -100)], [50]),
        ([(3, -1), (3, -1), (3, -2)], [7]),
        ([(-1, 0), (-2, 100)], [-50]),
        ([(5, 0), (5, 1)], [-100]),
        ([(1, 1), (2, 0), (3, -10)], [10]),
        ([(1, 0), (1, 0), (1, 0)], [-1000]),
        ([(7, 3)], [-123]),
        ([(4, 1), (4, 1), (4, 0)], [9]),
        ([(-2, 5), (1, -20), (3, 0)], [4]),
        ([(2, 2), (-2, 2)], [0]),
        ([(1, 5), (1, 5), (1, 6)], [-8]),
        ([(0, -100), (1, 0)], [-1000]),
        ([(9, -9), (8, -8), (7, -7)], [100]),
    ]
    while len(cases) < 28:
        n = rng.randint(1, 6)
        q = rng.randint(0, 6)
        lines = [(rng.randint(-5, 5), rng.randint(-20, 20)) for _ in range(n)]
        queries = [rng.randint(-20, 20) for _ in range(q)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        q = 150000
        lines = [(rng.randint(-10**6, 10**6), rng.randint(-10**9, 10**9)) for _ in range(n)]
        queries = [rng.randint(-10**9, 10**9) for _ in range(q)]
        cases.append((lines, queries))
    return cases
