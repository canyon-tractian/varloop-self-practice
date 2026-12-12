SPEC = '''
convex_hull_xor_batch_minimum(functions, queries)

You are given N functions and M query points. Function i is defined by nonnegative integers a_i and b_i as:
    f_i(x) = x XOR (a_i * x + b_i)
where XOR is bitwise XOR. For a query x, the xor cost of function i is:
    cost_i(x) = f_i(x) XOR x
Return a list of length M. For each query x_j, the answer is min_i cost_i(x_j). If functions is empty, return a list of None with length len(queries). If queries is empty, return [].

Rules:
- functions is a list of N tuples/lists [a_i, b_i]; queries is a list of M integers.
- 0 <= N <= 30000, 0 <= M <= 30000, 0 <= a_i, b_i <= 10^9, 0 <= x_j <= 10^9.
- Return only the list; do not print.
- The solution must handle N = M = 30000 in about one second.

Worked example:
functions = [(1, 10), (2, 0)]
queries = [0, 5, 20]
cost_1(x) = x + 10, cost_2(x) = 2 * x
answer = [0, 10, 30]
'''

ENTRY = "convex_hull_xor_batch_minimum"

def brute(functions, queries):
    if not functions:
        return [None] * len(queries)
    result = []
    for x in queries:
        best = None
        for a, b in functions:
            f = x ^ (a * x + b)
            cost = f ^ x
            if best is None or cost < best:
                best = cost
        result.append(best)
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([], [0, 1, 255]),
        ([(0, 7)], [0, 1, 100]),
        ([(3, 4)], [0, 1, 2, 10]),
        ([(1, 0), (1, 0)], [5, 6]),
        ([(2, 10), (2, 3)], [0, 1, 2, 100]),
        ([(1, 100), (2, 0)], [0, 1, 50, 100]),
        ([(5, 1), (1, 100), (3, 50)], [0, 10, 20, 30]),
        ([(0, 0)], [0]),
        ([(10 ** 9, 10 ** 9)], [10 ** 9]),
        ([(0, 1), (0, 2), (0, 3)], [7]),
        ([(1, 5), (2, 1), (3, 9)], [0, 1, 2, 3, 4]),
        ([(4, 20), (1, 0)], [0, 5, 10, 20]),
    ]
    for _ in range(13):
        n = rng.randint(1, 4)
        m = rng.randint(1, 5)
        funcs = [(rng.randint(0, 5), rng.randint(0, 20)) for _ in range(n)]
        qs = [rng.randint(0, 20) for _ in range(m)]
        cases.append((funcs, qs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        m = 30000
        funcs = [(rng.randint(0, 1000000), rng.randint(0, 1000000000)) for _ in range(n)]
        qs = [rng.randint(0, 1000000000) for _ in range(m)]
        cases.append((funcs, qs))
    return cases
