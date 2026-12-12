SPEC = '''cdq_offline_range_dominance_xor_count(points, queries)

You are given n points p_i = (x_i, y_i, z_i) and m queries q_j = (X_j, Y_j, mask_j, k_j).
For each query, count points i such that:
- x_i >= X_j
- y_i >= Y_j
- (z_i XOR mask_j) == k_j

Return a list of m integers, one count per query, in the same order as queries.

Input limits:
- 0 <= n, m <= 20000
- x_i, y_i, X_j, Y_j are integers in [0, 1000000000]
- z_i, mask_j, k_j are integers in [0, 2^30 - 1]
- All values are nonnegative integers.
- The solution must handle the largest sizes in about a second.

Worked example:
points = [[1, 2, 3], [4, 5, 6]]
queries = [[0, 0, 1, 2], [2, 2, 3, 5]]
returns [1, 1]

Explanation:
- Query (0, 0, 1, 2): z XOR 1 == 2 means z == 3, so only point (1, 2, 3) counts.
- Query (2, 2, 3, 5): z XOR 3 == 5 means z == 6, so only point (4, 5, 6) counts.
'''

ENTRY = "cdq_offline_range_dominance_xor_count"

def brute(points, queries):
    answers = []
    for X, Y, mask, k in queries:
        count = 0
        for x, y, z in points:
            if x >= X and y >= Y and ((z ^ mask) == k):
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([], [(0, 0, 0, 0)]))
    cases.append(([(5, 5, 7)], [(5, 5, 0, 7)]))
    cases.append(([(5, 5, 7)], [(6, 5, 0, 7)]))
    cases.append(([(5, 5, 7)], [(5, 6, 0, 7)]))
    cases.append(([(5, 5, 7)], [(5, 5, 0, 8)]))
    cases.append(([(5, 5, 7)], [(5, 5, 7, 0)]))
    cases.append(([(1, 1, 1), (1, 1, 2), (2, 1, 1), (1, 2, 1)], [(1, 1, 0, 1)]))
    cases.append(([(0, 0, 0), (10 ** 9, 10 ** 9, 10 ** 9)], [(0, 0, 0, 10 ** 9)]))
    cases.append(([(3, 4, 5)], [(3, 4, 5, 0)]))
    cases.append(([(3, 4, 5)], [(3, 4, 5, 1)]))
    cases.append(([(2, 2, 6), (2, 2, 7)], [(2, 2, 1, 7)]))
    for _ in range(18):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        points = [(rng.randint(0, 3), rng.randint(0, 3), rng.randint(0, 3)) for _ in range(n)]
        queries = [(rng.randint(0, 3), rng.randint(0, 3), rng.randint(0, 3), rng.randint(0, 3)) for _ in range(m)]
        cases.append((points, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        m = 20000
        points = [
            (rng.randint(0, 10 ** 9), rng.randint(0, 10 ** 9), rng.randint(0, (1 << 30) - 1))
            for _ in range(n)
        ]
        queries = [
            (rng.randint(0, 10 ** 9), rng.randint(0, 10 ** 9), rng.randint(0, (1 << 30) - 1), rng.randint(0, (1 << 30) - 1))
            for _ in range(m)
        ]
        cases.append((points, queries))
    return cases
