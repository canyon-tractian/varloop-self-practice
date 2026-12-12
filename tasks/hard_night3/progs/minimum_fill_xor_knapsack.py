import itertools

SPEC = '''
minimum_fill_xor_knapsack(items, target, penalty)

items is a list of (mask, cost) tuples. mask and target are nonnegative integers that fit in 64 bits. cost and penalty are nonnegative integers. Choose any subset of items whose masks have bitwise XOR equal to target. The objective value is the sum of chosen costs plus penalty times the number of chosen items.

Return exactly a tuple (best_cost, best_count, best_indices), where best_indices is the sorted list of 0-based indices of the chosen items and best_count equals len(best_indices). If no subset achieves target, return (None, 0, []). If several subsets have the same best_cost, return the sorted index list that is lexicographically smallest.

Input limits: 0 <= len(items) <= 250; masks and target are 64-bit nonnegative integers; costs and penalty are nonnegative integers up to 10^9. The solution must handle the largest sizes in about a second.

Worked example:
items = [(0b1010, 3), (0b0110, 2), (0b1100, 5)]
target = 0b1100
penalty = 1
returns (6, 1, [2])
'''

ENTRY = "minimum_fill_xor_knapsack"

def brute(items, target, penalty):
    n = len(items)
    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            x = 0
            cost = 0
            for i in idxs:
                mask, item_cost = items[i]
                x ^= mask
                cost += item_cost
            if x == target:
                objective = cost + penalty * size
                candidate = (objective, idxs)
                if best is None or candidate < best:
                    best = candidate
    if best is None:
        return (None, 0, [])
    objective, idxs = best
    return (objective, len(idxs), list(idxs))

def gen_small(rng):
    cases = [
        ([], 0, 0),
        ([], 5, 3),
        ([(0, 0)], 0, 0),
        ([(5, 3)], 5, 2),
        ([(5, 3)], 7, 2),
        ([(5, 4), (5, 4)], 5, 1),
        ([(0b1010, 3), (0b0110, 2), (0b1100, 5)], 0b1100, 1),
        ([(1 << 63, 10)], 1 << 63, 4),
        ([(1 << 63, 10)], 0, 4),
        ([(3, 0), (5, 0)], 6, 0),
        ([(1, 1), (1, 1)], 0, 0),
        ([(1, 1), (1, 1)], 1, 0),
        ([(0, 0), (0, 0)], 0, 5),
        ([(7, 2), (7, 2), (7, 2)], 7, 0),
        ([(0b1111, 1), (0b1111, 1)], 0, 0),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        items = [(rng.randint(0, 15), rng.randint(0, 5)) for _ in range(n)]
        target = rng.randint(0, 15)
        penalty = rng.randint(0, 3)
        cases.append((items, target, penalty))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        items = [(rng.randint(0, (1 << 12) - 1), rng.randint(0, 1000)) for _ in range(n)]
        target = rng.randint(0, (1 << 12) - 1)
        penalty = rng.randint(0, 20)
        cases.append((items, target, penalty))
    return cases
