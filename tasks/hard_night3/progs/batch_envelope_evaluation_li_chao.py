SPEC = '''
batch_envelope_evaluation_li_chao(lines, queries)

lines is a list of (a, b) pairs, meaning the line y = a*x + b.
queries is a list of integer x values.
For each query x, compute the lower envelope of the lines at x:
    min(a*x + b for (a, b) in lines)
Return a list with one value per query, in the same order.
If lines is empty, return None for each query. If queries is empty, return [].
All inputs are integers. Coefficients and query values are within [-10^9, 10^9].
Limits: 0 <= len(lines) <= 200000, 0 <= len(queries) <= 200000.
The solution must handle the largest sizes in about a second.

Worked example:
    lines = [(1, 0), (-1, 2)]
    queries = [0, 1, 2]
    returns [0, 1, 0]
    because at x=0 the values are 0 and 2; at x=1 both lines give 1; at x=2 the values are 2 and 0.
'''

ENTRY = "batch_envelope_evaluation_li_chao"

def brute(lines, queries):
    result = []
    for x in queries:
        if not lines:
            result.append(None)
            continue
        result.append(min(a * x + b for a, b in lines))
    return result

def gen_small(rng):
    cases = [
        ([], [0, 1, -5]),
        ([], []),
        ([(1, 0)], []),
        ([(1, 0)], [5]),
        ([(1, 0), (-1, 2)], [0, 1, 2]),
        ([(2, 0), (-2, 0)], [0, 1, -1]),
        ([(1, 1), (1, 1)], [3]),
        ([(-3, 5), (2, -1)], [0, 1, 2, 3]),
        ([(10**6, -10**6), (-10**6, 10**6)], [0, 10**6, -10**6]),
        ([(0, 7)], [-100, 0, 100]),
        ([(5, -3), (5, 4)], [-2, 0, 2]),
        ([(-1, -100), (1, 100), (0, 0)], [-50, 0, 50]),
        ([(3, 0), (-3, 0), (0, 10)], [0, 1, -1]),
        ([(7, 2), (-7, 2)], [0, 1, 2]),
        ([(1, 100), (2, 0), (3, -100)], [-10, 0, 10]),
    ]
    for _ in range(15):
        n_lines = rng.randint(1, 6)
        n_queries = rng.randint(1, 6)
        lines = [(rng.randint(-20, 20), rng.randint(-20, 20)) for _ in range(n_lines)]
        queries = [rng.randint(-20, 20) for _ in range(n_queries)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        lines = [(rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)) for _ in range(200000)]
        queries = [rng.randint(-10**9, 10**9) for _ in range(200000)]
        cases.append((lines, queries))
    return cases
