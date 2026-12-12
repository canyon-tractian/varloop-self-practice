import itertools

SPEC = '''
cyclic_convex_knapsack_min_assignment(n, cost)

You are given n people labeled 0, 1, ..., n-1 and n locations labeled 0, 1, ..., n-1 on a circle.
cost is a list of n nonnegative integers representing a cyclically convex cost function: cost[0] == 0, cost[k] depends only on d = min(k, n - k), and cost[k] is nondecreasing as d increases.

Choose a permutation p of the n locations, where p[i] is the location chosen by person i. All locations must be used exactly once.
Forbidden adjacent choices: person i may not choose location i or location (i + 1) mod n.
For every unordered pair of people i < j, the pair cost is cost[(p[i] - p[j] + i - j) mod n].
Return the minimum possible sum of pair costs over all unordered pairs of people. All index arithmetic is modulo n.
If no valid assignment exists, return None.

Input size limits: 0 <= n <= 16; len(cost) == n; cost entries are nonnegative integers. The solution must handle n = 16 in about a second.

Worked example:
cyclic_convex_knapsack_min_assignment(3, [0, 1, 1]) == 3
The only valid assignment is p = (2, 0, 1). The pair costs are 1, 1, and 1, for a total of 3.
'''

ENTRY = "cyclic_convex_knapsack_min_assignment"


def brute(n, cost):
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        valid = True
        for i, p in enumerate(perm):
            if p == i or p == (i + 1) % n:
                valid = False
                break
        if not valid:
            continue
        total = 0
        for i in range(n):
            pi = perm[i]
            for j in range(i + 1, n):
                idx = (pi - perm[j] + i - j) % n
                total += cost[idx]
        if best is None or total < best:
            best = total
    return best


def gen_small(rng):
    tuples = []
    tuples.append((0, []))
    tuples.append((1, [0]))
    tuples.append((2, [0, 1]))
    for n in [3, 4, 5]:
        tuples.append((n, [min(k, n - k) ** 2 for k in range(n)]))
    for n in [3, 4, 5]:
        tuples.append((n, [0] * n))
    for n in [4, 5]:
        cost = [0] * n
        for k in range(1, n):
            d = min(k, n - k)
            cost[k] = 10 ** 9 if d == n // 2 else 1
        tuples.append((n, cost))
    while len(tuples) < 30:
        n = rng.randint(3, 5)
        kind = rng.randint(0, 2)
        if kind == 0:
            cost = [min(k, n - k) ** 2 for k in range(n)]
        elif kind == 1:
            cost = [0] * n
        else:
            cost = [0] * n
            for k in range(1, n):
                d = min(k, n - k)
                cost[k] = 10 ** 6 if d == n // 2 else 1
        tuples.append((n, cost))
    return tuples


def gen_large(rng):
    cost1 = [min(k, 16 - k) ** 2 for k in range(16)]
    cost2 = [0] * 16
    cost3 = [0] * 16
    for k in range(1, 16):
        d = min(k, 16 - k)
        cost3[k] = 10 ** 9 if d == 8 else 1
    return [(16, cost1), (16, cost2), (16, cost3)]
