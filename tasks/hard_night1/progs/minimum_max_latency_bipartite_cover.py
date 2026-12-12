import itertools

SPEC = '''
minimum_max_latency_bipartite_cover(latency)

Given a square list of lists `latency` of integers, where `latency[i][j]` is the latency of pairing row vertex i with column vertex j, choose a perfect matching between the row vertices and column vertices that minimizes the maximum latency assigned to any chosen pair.

Return the minimum possible maximum latency. The empty matrix returns 0. For a 1x1 matrix return that single value. Ties are allowed. Input size: n = len(latency) <= 150, latency is n x n, and entries are integers from 0 to 10^9 inclusive. The solution must handle the largest sizes in about a second.

Worked example:
latency = [[4, 1], [2, 3]]
The two perfect matchings have maximum latencies 4 (pairs (0,0),(1,1)) and 2 (pairs (0,1),(1,0)). Return 2.
'''

ENTRY = "minimum_max_latency_bipartite_cover"

def brute(latency):
    if not latency:
        return 0
    n = len(latency)
    best = None
    for perm in itertools.permutations(range(n)):
        current = 0
        for i in range(n):
            value = latency[i][perm[i]]
            if value > current:
                current = value
        if best is None or current < best:
            best = current
    return best

def gen_small(rng):
    fixed = [
        [],
        [[7]],
        [[0]],
        [[10 ** 9]],
        [[[1, 2], [2, 1]]],
        [[[2, 1], [1, 2]]],
        [[[3, 3], [3, 3]]],
        [[[1, 9], [9, 1]]],
        [[[5, 1], [1, 5]]],
        [[[2, 2], [1, 1]]],
        [[[4, 1], [2, 3]]],
        [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]],
        [[[9, 8, 7], [6, 5, 4], [3, 2, 1]]],
        [[[2, 5, 3], [4, 1, 6], [7, 8, 9]]],
    ]
    cases = [(matrix,) for matrix in fixed]
    while len(cases) < 30:
        n = rng.randint(2, 5)
        matrix = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        cases.append((matrix,))
    return cases

def gen_large(rng):
    n = 150
    return [
        ([[rng.randint(1, 10 ** 9) for _ in range(n)] for _ in range(n)],),
        ([[rng.randint(0, 5) for _ in range(n)] for _ in range(n)],),
        ([[((i * 37 + j * 11 + (1000 if i == j else 0)) % 1000) for j in range(n)] for i in range(n)],),
    ]
