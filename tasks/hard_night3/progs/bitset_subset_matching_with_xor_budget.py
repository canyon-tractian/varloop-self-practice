import random

SPEC = '''
bitset_subset_matching_with_xor_budget(items, budget)

items is a list of [mask, weight] pairs. mask is a nonnegative integer with at most 16 bits. weight is a nonnegative integer. budget is an integer from 0 to 16.

Choose a nonempty subset of items whose masks have XOR with exactly `budget` set bits. Return the minimum possible sum of the chosen item weights. Return -1 if no such nonempty subset exists.

Input size limits: up to 3000 items, masks are 16-bit, weights are up to 10^9, and budget is between 0 and 16. A solution must handle the largest inputs in about a second.

Worked example:
items = [[1, 10], [2, 20], [6, 100]]
budget = 2
The subset {0, 1} has XOR 1 ^ 2 = 3, which has exactly 2 set bits, with total weight 10 + 20 = 30. No cheaper subset works, so the return value is 30.
'''

ENTRY = "bitset_subset_matching_with_xor_budget"

def brute(items, budget):
    n = len(items)
    best = None
    for choice in range(1, 1 << n):
        x = 0
        w = 0
        for i in range(n):
            if (choice >> i) & 1:
                x ^= items[i][0]
                w += items[i][1]
        if x.bit_count() == budget:
            if best is None or w < best:
                best = w
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 0),
        ([[0, 5]], 0),
        ([[0, 5]], 1),
        ([[1, 10]], 0),
        ([[1, 10]], 1),
        ([[3, 4], [3, 6]], 0),
        ([[3, 4], [3, 6]], 2),
        ([[1, 5], [1, 5]], 0),
        ([[1, 5], [2, 7]], 2),
        ([[7, 1]], 3),
        ([[7, 1]], 4),
        ([[5, 9], [3, 2], [6, 8]], 2),
        ([[0b1010, 4], [0b0101, 4]], 2),
        ([[0b1111, 3]], 4),
        ([[0b1111, 3]], 5),
        ([[0b1100, 2], [0b0011, 2]], 2),
        ([[0b0011, 1], [0b1100, 1], [0b1111, 100]], 4),
        ([[0b0001, 100], [0b0010, 100], [0b0100, 100]], 3),
        ([[0b0101, 1], [0b0101, 2]], 0),
        ([[0b0101, 1], [0b0101, 2]], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        m = rng.randint(1, 4)
        items = [[rng.getrandbits(m), rng.randint(0, 20)] for _ in range(n)]
        budget = rng.randint(0, m)
        cases.append((items, budget))
    return cases

def gen_large(rng):
    cases = []
    m = 16
    n = 3000
    budget = 8
    for _ in range(3):
        items = []
        good_mask = sum(1 << i for i in rng.sample(range(m), budget))
        items.append([good_mask, 1])
        for _ in range(n - 1):
            items.append([rng.getrandbits(m), rng.randint(1, 10 ** 9)])
        cases.append((items, budget))
    return cases
