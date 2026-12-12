SPEC = '''
convex_hull_slope_envelope_batch_query(lines, queries)

Given n lines y = m_i*x + c_i, where the slopes m_i are distinct integers and c_i are integers, and q query x-coordinates, compute the upper-envelope value at each query x:

    answer[j] = max_i (m_i * queries[j] + c_i)

Return a list of q integers in query order. If lines is empty, return []. If queries is empty, return []. If several lines attain the maximum at a query x, return that maximum value only.

Input size limits: n and q are at most 200000. Slopes are distinct integers in [-10^9, 10^9]. Intercepts and query x-coordinates are integers in [-10^9, 10^9]. The solution must handle the largest sizes in about a second.

Worked example:
    lines = [[1, 0], [2, -10], [3, -100]]
    queries = [0, 5, 10]
    returns [0, 5, 10]
    because at x=0 the values are [0, -10, -100]; at x=5 they are [5, 0, -85]; at x=10 they are [10, 10, -70].
'''

ENTRY = "convex_hull_slope_envelope_batch_query"

def brute(lines, queries):
    if not lines:
        return []
    answers = []
    for x in queries:
        best = None
        for m, c in lines:
            value = m * x + c
            if best is None or value > best:
                best = value
        answers.append(best)
    return answers

def gen_small(rng):
    cases = [
        ([], [0, 1]),
        ([[1, 2]], [0, 5, -3]),
        ([[1, 0], [2, -10]], [5]),
        ([[1, 0], [2, -10], [3, -100]], [0, 5, 10]),
        ([[-1, 5], [1, -5]], [0]),
        ([[0, 7], [1, -100]], [100]),
        ([[1, 0], [2, -10]], [10]),
        ([[-1000, 10**9], [1000, -10**9]], [0]),
        ([[5, -3]], []),
        ([[3, 4], [-2, 9], [7, 0]], [2, -1, 4]),
        ([[1, 1], [2, 2], [3, 3]], [0, 1, 2]),
        ([[-5, 100], [-1, 0], [4, -50]], [3]),
        ([[2, 100], [-3, -100]], [-10, 0, 10]),
        ([[10, -1000], [-10, 1000]], [0]),
        ([[1, 0], [-1, 0]], [0, 1, -1]),
    ]
    for _ in range(15):
        n = rng.randint(0, 4)
        q = rng.randint(0, 4)
        slopes = rng.sample(list(range(-6, 7)), n)
        lines = [[m, rng.randint(-10, 10)] for m in slopes]
        queries = [rng.randint(-6, 6) for _ in range(q)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        slopes = list(range(-100000, 100000))
        rng.shuffle(slopes)
        lines = [[m, rng.randint(-10**9, 10**9)] for m in slopes]
        queries = [rng.randint(-10**9, 10**9) for _ in range(q)]
        cases.append((lines, queries))
    return cases
