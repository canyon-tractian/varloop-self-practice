import random
import itertools

SPEC = '''
min_plus_convolution_count_paths(layer_costs, transition_costs, mod)

layer_costs is a list of L lists, each inner list has length n. transition_costs is a list of L-1 lists, each list is n by n; transition_costs[l][i][j] is the cost of moving from node i in layer l to node j in layer l+1.

A path is a sequence v_0, ..., v_{L-1} with 0 <= v_l < n. Its cost is:

sum_{l=0}^{L-1} layer_costs[l][v_l] + sum_{l=0}^{L-2} transition_costs[l][v_l][v_{l+1}]

Return the number of paths whose cost equals the minimum path cost, modulo mod. mod is a prime.

Rules:
- If L == 0, return 0.
- If L == 1, transition_costs is empty; return the number of indices i in layer 0 whose layer_costs[0][i] is minimal, modulo mod.
- All costs are integers with absolute value at most 10^9.
- Input limits: 1 <= L <= 64, 1 <= n <= 64. The largest inputs must be handled in about a second.

Worked example:
layer_costs = [[1, 2], [3, 4]]
transition_costs = [[[10, 0], [0, 10]]]
mod = 1000000007

Path costs:
(0, 0): 1 + 10 + 3 = 14
(0, 1): 1 + 0 + 4 = 5
(1, 0): 2 + 0 + 3 = 5
(1, 1): 2 + 10 + 4 = 16

The minimum cost is 5 and is achieved by 2 paths, so the function returns 2.
'''

ENTRY = "min_plus_convolution_count_paths"


def brute(layer_costs, transition_costs, mod):
    L = len(layer_costs)
    if L == 0:
        return 0
    n = len(layer_costs[0])
    if L == 1:
        best = min(layer_costs[0])
        return sum(1 for x in layer_costs[0] if x == best) % mod

    best = None
    count = 0
    for path in itertools.product(range(n), repeat=L):
        cost = sum(layer_costs[l][path[l]] for l in range(L))
        for l in range(L - 1):
            cost += transition_costs[l][path[l]][path[l + 1]]
        if best is None or cost < best:
            best = cost
            count = 1
        elif cost == best:
            count += 1
    return count % mod


def gen_small(rng):
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
              53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    tuples = [
        ([], [], 7),
        ([[5]], [], 7),
        ([[3, 3, 3]], [], 5),
        ([[1, 2], [2, 1]], [[[0, 1], [1, 0]]], 7),
        ([[0, 0], [0, 0], [0, 0]],
         [[[0, 0], [0, 0]], [[0, 0], [0, 0]]], 11),
        ([[10, -5], [-5, 10]], [[[1, 2], [3, 4]]], 13),
    ]
    for _ in range(30):
        L = rng.randint(1, 3)
        n = rng.randint(1, 3)
        layer_costs = [[rng.randint(-20, 20) for _ in range(n)] for _ in range(L)]
        transition_costs = [[[rng.randint(-10, 10) for _ in range(n)]
                             for _ in range(n)] for _ in range(L - 1)]
        tuples.append((layer_costs, transition_costs, rng.choice(primes)))
    return tuples


def gen_large(rng):
    mod = 1000000007
    tuples = []
    for _ in range(3):
        L = 64
        n = 64
        layer_costs = [[rng.randint(-1000, 1000) for _ in range(n)] for _ in range(L)]
        transition_costs = [[[rng.randint(-1000, 1000) for _ in range(n)]
                             for _ in range(n)] for _ in range(L - 1)]
        tuples.append((layer_costs, transition_costs, mod))
    return tuples
