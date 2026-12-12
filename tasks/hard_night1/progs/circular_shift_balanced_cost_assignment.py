import itertools

SPEC = '''
circular_shift_balanced_cost_assignment(n, C)

You are given n items on a cycle and an n x n integer cost matrix C. For each row i, choose a shift k_i in {0, 1, ..., n - 1}. Row i is assigned to column (i + k_i) mod n. The assignment is valid exactly when the columns used are a permutation of 0, 1, ..., n - 1. The balanced mismatch cost is the sum over rows of C[i][(i + k_i) mod n].

Return a tuple (total_cost, shifts), where total_cost is the minimum valid cost and shifts is the list of chosen k_i values. If several valid shift lists attain the minimum cost, return the lexicographically smallest shift list. For n = 0, return (0, []).

Input limits: 0 <= n <= 200; C is an n x n list of lists of integers; every entry satisfies 0 <= C[i][j] <= 1000000000. The solution must handle n = 200 in about one second.

Worked example:
n = 3
C = [[3, 1, 2], [2, 4, 5], [6, 7, 8]]
The minimum cost is 11. One optimal assignment is row 0 -> column 1, row 1 -> column 0, row 2 -> column 2, with shifts [1, 2, 0]. The other optimal shift list is [2, 2, 2], so the lexicographically smallest optimal shifts are [1, 2, 0].
Return (11, [1, 2, 0]).
'''

ENTRY = "circular_shift_balanced_cost_assignment"

def brute(n, C):
    if n == 0:
        return (0, [])
    best_cost = None
    best_k = None
    for k in itertools.product(range(n), repeat=n):
        cols = [(i + k[i]) % n for i in range(n)]
        if sorted(cols) != list(range(n)):
            continue
        cost = 0
        for i in range(n):
            cost += C[i][cols[i]]
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_k = list(k)
    return (best_cost, best_k)

def gen_small(rng):
    cases = [
        (0, []),
        (1, [[7]]),
        (2, [[1, 2], [3, 4]]),
        (2, [[5, 5], [5, 5]]),
        (3, [[0, 0, 0], [0, 0, 0], [0, 0, 0]]),
        (3, [[9, 8, 7], [6, 5, 4], [3, 2, 1]]),
        (4, [[10 ** 9, 0, 0, 0], [0, 10 ** 9, 0, 0], [0, 0, 10 ** 9, 0], [0, 0, 0, 10 ** 9]]),
        (5, [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]),
    ]
    while len(cases) < 25:
        n = rng.choice([0, 1, 2, 3, 4, 5])
        C = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        cases.append((n, C))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        C = [[rng.randint(0, 1000) for _ in range(n)] for _ in range(n)]
        cases.append((n, C))
    return cases
