import itertools
import random

SPEC = '''
minimum_bottleneck_matching_two_sided(n, costs)

You are given a square n by n nonnegative integer cost matrix `costs`.
Find a perfect matching between left vertices 0..n-1 and right vertices 0..n-1.
For a matching, let its bottleneck be the maximum edge cost used, and let its total cost be the sum of edge costs.
Choose the matching that lexicographically minimizes `(bottleneck, total_cost)`.

Return a tuple `(bottleneck, total_cost, matching)` where `matching` is a list of `[i, j]` pairs sorted by `i`, meaning left vertex `i` is matched to right vertex `j`.

Rules:
- `1 <= n <= 200`.
- `costs` is a list of `n` lists of `n` integers.
- Every cost is an integer between `0` and `10**9` inclusive.
- The solution must handle the largest sizes in about one second.
- Return only plain Python literals.

Worked example:
`minimum_bottleneck_matching_two_sided(2, [[5, 1], [2, 3]])`
returns `(2, 3, [[0, 1], [1, 0]])`, because the swapped matching uses costs `1` and `2`, with bottleneck `2` and total `3`.
'''

ENTRY = "minimum_bottleneck_matching_two_sided"

def brute(n, costs):
    best = None
    for perm in itertools.permutations(range(n)):
        bottleneck = 0
        total = 0
        for i in range(n):
            c = costs[i][perm[i]]
            if c > bottleneck:
                bottleneck = c
            total += c
        candidate = (bottleneck, total, [[i, perm[i]] for i in range(n)])
        if best is None or candidate[:2] < best[:2]:
            best = candidate
    return best

def gen_small(rng):
    tuples = [
        (1, [[7]]),
        (1, [[0]]),
        (2, [[1, 2], [3, 4]]),
        (2, [[5, 5], [5, 5]]),
        (2, [[0, 1000000000], [1000000000, 0]]),
        (2, [[9, 1], [1, 9]]),
        (3, [[2, 8, 5], [7, 1, 4], [3, 6, 2]]),
        (3, [[4, 4, 4], [4, 4, 4], [4, 4, 4]]),
        (3, [[0, 0, 9], [9, 0, 0], [0, 9, 0]]),
        (4, [[3, 1, 4, 1], [5, 9, 2, 6], [5, 3, 5, 8], [9, 7, 9, 3]]),
        (4, [[2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2]]),
        (4, [[0, 100, 0, 100], [100, 0, 100, 0], [0, 100, 0, 100], [100, 0, 100, 0]]),
    ]
    while len(tuples) < 25:
        n = rng.choice([1, 2, 3, 4])
        costs = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        tuples.append((n, costs))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200
        costs = [[rng.randint(0, 10000) for _ in range(n)] for _ in range(n)]
        tuples.append((n, costs))
    return tuples
