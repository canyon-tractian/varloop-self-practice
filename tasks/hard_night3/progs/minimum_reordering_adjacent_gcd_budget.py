import random
import math
import itertools

SPEC = '''
minimum_reordering_adjacent_gcd_budget(a, budgets, cost)

Given a list `a` of n positive integers, a list `budgets` of length n-1 of nonnegative integers, and an n x n list `cost` of nonnegative integers, find a permutation `pi` of indices 0..n-1 such that for every adjacent position j (0-based, 0 <= j <= n-2),
    gcd(a[pi[j]], a[pi[j+1]]) <= budgets[j].
The cost of a permutation is sum_{j=0}^{n-1} cost[pi[j]][j].
Return the minimum such cost, or -1 if no permutation satisfies all budgets.

Input size limits: 0 <= n <= 18; values in `a` are positive integers up to 10^9; budgets are nonnegative integers up to 10^9; cost entries are nonnegative integers up to 10^6. A solution must handle n = 18 in about one second.

Worked example:
minimum_reordering_adjacent_gcd_budget([6, 9], [3], [[10, 1], [2, 20]]) == 3
because gcd(6, 9) == 3 satisfies the only budget, and the permutation [1, 0] costs cost[1][0] + cost[0][1] == 2 + 1 == 3.
'''

ENTRY = "minimum_reordering_adjacent_gcd_budget"

def brute(a, budgets, cost):
    n = len(a)
    if n == 0:
        return 0
    if n == 1:
        return cost[0][0]
    best = None
    for perm in itertools.permutations(range(n)):
        ok = True
        for j in range(n - 1):
            if math.gcd(a[perm[j]], a[perm[j + 1]]) > budgets[j]:
                ok = False
                break
        if not ok:
            continue
        total = sum(cost[perm[j]][j] for j in range(n))
        if best is None or total < best:
            best = total
    return -1 if best is None else best

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([5], [], [[7]]),
        ([6, 9], [3], [[10, 1], [2, 20]]),
        ([2, 2], [2], [[5, 5], [5, 5]]),
        ([4, 6], [1], [[1, 2], [3, 4]]),
        ([6, 10], [2], [[0, 0], [0, 0]]),
        ([7, 8], [1], [[3, 4], [5, 6]]),
        ([1, 1, 1], [1, 1], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        ([9, 15], [3], [[8, 1], [2, 7]]),
        ([12, 18], [6], [[9, 9], [9, 9]]),
        ([5, 7], [0], [[1, 2], [3, 4]]),
        ([2, 4, 8], [2, 2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.choice([1, 2, 3, 4, 5, 6, 7, 9, 10]) for _ in range(n)]
        budgets = [rng.choice([0, 1, 2, 3, 6, 10]) for _ in range(n - 1)]
        cost = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        tuples.append((a, budgets, cost))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 18
        a = [rng.choice([1, 2, 3, 5, 7, 11, 13, 17, 19, 23]) for _ in range(n)]
        budgets = [10 ** 9 for _ in range(n - 1)]
        cost = [[rng.randint(0, 100) for _ in range(n)] for _ in range(n)]
        out.append((a, budgets, cost))
    return out
