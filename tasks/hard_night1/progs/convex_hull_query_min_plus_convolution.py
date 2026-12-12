import random

SPEC = '''
convex_hull_query_min_plus_convolution(lines, queries)

Given n candidate lines y = a_i*x + b_i and m numeric query points q_j, return the list of m integers
min_{0 <= i < n} (q_j*a_i + b_i), in the same order as queries.

Input:
- lines: list of n pairs [a_i, b_i], integers. 1 <= n <= 100000.
- queries: list of m integers q_j. 0 <= m <= 100000.
- a_i, b_i, q_j are integers in [-1000000000, 1000000000]. Products may exceed 64 bits; Python integers are used.
- If queries is empty, return [].

Output:
- Return exactly a list of length m of integers. Do not modify the inputs.

Rules:
- The solution must handle n = 100000 and m = 100000 within about one second.

Worked example:
lines = [[1, 5], [-1, 5], [2, 100]]
queries = [-10, 0, 10]
return [-5, 5, -5]
'''

ENTRY = "convex_hull_query_min_plus_convolution"

def brute(lines, queries):
    if not lines:
        return [None for _ in queries]
    return [min(q * a + b for a, b in lines) for q in queries]

def gen_small(rng):
    cases = [
        ([[1, 2]], []),
        ([[1, 2]], [0]),
        ([[1, 2]], [5, -3, 10**9]),
        ([[0, 7]], [100, -100]),
        ([[5, -5]], [0]),
        ([[1, 10], [1, 20]], [3, -4]),
        ([[2, -1], [2, -9]], [0, 5]),
        ([[1, 5], [-1, 5], [2, 100]], [-10, 0, 10]),
        ([[1, 0], [-1, 0]], [0]),
        ([[3, -2], [3, -2]], [4]),
        ([[10**9, -10**9], [-10**9, 10**9]], [10**9]),
        ([[10**9, 10**9], [-10**9, -10**9]], [-10**9]),
        ([[5, 5], [-5, 5], [0, 100]], [0, 1, -1]),
        ([[1, 100], [2, 0], [3, 100]], [0, 1, 2, 3]),
        ([[1, 0], [2, -100], [3, 0]], [0, 50, 100]),
        ([[-2, 8], [4, -1], [1, 3]], [-5, 0, 5]),
        ([[7, 0], [-7, 0], [0, 2]], [-10, 0, 10]),
        ([[1, 1], [2, 1], [3, 1]], [0, 1, 2]),
        ([[1, 0], [1, 0], [2, -1]], [0, 1, 2]),
        ([[-1, -100], [1, -100], [0, 50]], [-20, 0, 20]),
        ([[2, 2], [-2, 2], [2, -2]], [0, 1, -1]),
        ([[10, -1], [-10, -1], [0, 100]], [-100, 0, 100]),
        ([[4, 6], [-4, 6]], [-2, 0, 2]),
        ([[1, -100], [2, -50], [3, -25]], [0, 1, 2, 3]),
    ]
    for _ in range(12):
        n = rng.randint(1, 4)
        m = rng.randint(0, 4)
        lines = [[rng.randint(-5, 5), rng.randint(-5, 5)] for _ in range(n)]
        queries = [rng.randint(-5, 5) for _ in range(m)]
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        m = 100000
        lines = [[rng.randint(-10**9, 10**9), rng.randint(-10**9, 10**9)] for _ in range(n)]
        queries = [rng.randint(-10**9, 10**9) for _ in range(m)]
        cases.append((lines, queries))
    return cases
