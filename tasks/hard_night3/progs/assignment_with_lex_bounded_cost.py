import itertools

SPEC = '''assignment_with_lex_bounded_cost(cost, bound)

You are given a square integer matrix `cost` of size n x n (n workers, n jobs) and an integer `bound`. Assign each worker to a distinct job (a permutation pi of range(n), where worker i receives job pi[i]). The assignment cost is sum(cost[i][pi[i]] for i in range(n)). The lexicographic worker cost vector is (cost[0][pi[0]], cost[1][pi[1]], ..., cost[n-1][pi[n-1]]).

Return the permutation pi (a list of job indices, one per worker) that minimizes this vector lexicographically among all permutations whose assignment cost is <= bound. If no permutation satisfies the bound, return None. If several permutations give the same minimal vector, return the one that is lexicographically smallest as a list of job indices.

Limits: 0 <= n <= 12; 0 <= cost[i][j] <= 9; 0 <= bound <= 40. The solution must handle n = 12 within about one second.

Worked example: cost = [[2, 0], [1, 3]], bound = 4. Feasible permutations include pi = [1, 0], with cost 0 + 1 = 1 and vector (0, 1). The minimal vector is (0, 1), so return [1, 0].'''

ENTRY = "assignment_with_lex_bounded_cost"

def brute(cost, bound):
    n = len(cost)
    best = None
    best_vec = None
    for pi in itertools.permutations(range(n)):
        vec = tuple(cost[i][pi[i]] for i in range(n))
        if sum(vec) <= bound:
            if best_vec is None or vec < best_vec:
                best_vec = vec
                best = list(pi)
    return best

def gen_small(rng):
    cases = [
        ([], 0),
        ([[7]], 6),
        ([[7]], 7),
        ([[1, 2], [3, 4]], 5),
        ([[1, 1], [1, 1]], 2),
        ([[0, 9], [9, 0]], 0),
        ([[5, 5], [5, 5]], 9),
        ([[2, 0], [0, 2]], 2),
        ([[3, 1], [2, 4]], 3),
        ([[4, 0], [0, 4], [2, 2]], 4),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 100),
        ([[9, 9], [9, 9]], 17),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 4)
        cost = [[rng.randint(0, 3) for _ in range(n)] for _ in range(n)]
        bound = rng.randint(0, 2 * n)
        cases.append((cost, bound))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 12
        cost = [[rng.randint(0, 2) for _ in range(n)] for _ in range(n)]
        bound = rng.randint(12, 18)
        cases.append((cost, bound))
    return cases
