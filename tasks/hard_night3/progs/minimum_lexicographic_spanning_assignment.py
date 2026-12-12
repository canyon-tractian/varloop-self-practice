import itertools

SPEC = '''
minimum_lexicographic_spanning_assignment(costs)

You are given a complete bipartite assignment problem between n left vertices and n right vertices. costs is an n by n list of nonnegative integers: costs[i][j] is the cost of assigning left vertex i to right vertex j.

Find a permutation p of range(n) such that p[i] is the right vertex assigned to left vertex i. The cost tuple of p is (costs[0][p[0]], costs[1][p[1]], ..., costs[n-1][p[n-1]]).

Return the list p that is lexicographically smallest among all permutations p whose cost tuple is lexicographically minimal. Lexicographic order is used first on cost tuples and then on the returned list p.

Rules:
- n is between 0 and 1000 inclusive.
- costs has exactly n rows, each with exactly n nonnegative integer entries.
- p must be a permutation of 0, 1, ..., n-1.
- The returned value is a list of n integers.
- For n = 0, return [].
- The solution must handle the largest allowed inputs in about one second.

Worked example:
costs = [[9, 2, 7], [3, 4, 1], [5, 8, 6]]
returns [1, 2, 0]
because the row costs are (2, 1, 5), and no other permutation has a lexicographically smaller cost tuple.
'''

ENTRY = "minimum_lexicographic_spanning_assignment"

def brute(costs):
    n = len(costs)
    best_key = None
    best_perm = None
    for perm in itertools.permutations(range(n)):
        cost_tuple = tuple(costs[i][perm[i]] for i in range(n))
        key = (cost_tuple, perm)
        if best_key is None or key < best_key:
            best_key = key
            best_perm = perm
    return list(best_perm)

def gen_small(rng):
    cases = [
        ([],),
        ([[7]],),
        ([[3, 1], [2, 4]],),
        ([[1, 1], [1, 1]],),
        ([[5, 1, 9], [2, 8, 3], [7, 4, 6]],),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]],),
        ([[10, 9, 8], [7, 6, 5], [4, 3, 2]],),
        ([[2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2]],),
        ([[1, 9, 9, 9], [9, 1, 9, 9], [9, 9, 1, 9], [9, 9, 9, 1]],),
        ([[4, 1, 3, 2], [2, 4, 1, 3], [3, 2, 4, 1], [1, 3, 2, 4]],),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        limit = rng.randint(0, 3)
        costs = [[rng.randint(0, limit) for _ in range(n)] for _ in range(n)]
        cases.append((costs,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        costs = [[rng.randint(0, 1000000) for _ in range(n)] for _ in range(n)]
        cases.append((costs,))
    return cases
