import itertools

SPEC = '''
knapsack_xor_subset_at_most_weight_limit(items, B, budget)

items is a list of (weight, key) tuples. weight is a positive integer, key is an integer from 0 to 255.
Choose a nonempty subset of items whose total weight is at most B. The xor of the chosen keys must have at least `budget` set bits.
Return the minimum xor value achievable under those constraints, or -1 if no nonempty subset works.

Input limits: len(items) <= 300, 0 <= B <= 500, 1 <= weight <= 20, 0 <= key <= 255, 0 <= budget <= 8.
The solution must handle the largest inputs in about one second.

Worked example:
items = [(3, 5), (4, 6), (2, 9)], B = 7, budget = 2
The subset {item 0, item 1} has weight 3 + 4 = 7 and xor 5 ^ 6 = 3, whose binary form is 0b011 and has 2 set bits. No smaller xor is achievable, so the return value is 3.
'''

ENTRY = "knapsack_xor_subset_at_most_weight_limit"

def brute(items, B, budget):
    n = len(items)
    best = None
    for size in range(1, n + 1):
        for idxs in itertools.combinations(range(n), size):
            w = 0
            x = 0
            for i in idxs:
                wi, ki = items[i]
                w += wi
                x ^= ki
            if w <= B and bin(x).count("1") >= budget:
                if best is None or x < best:
                    best = x
    return -1 if best is None else best

def gen_small(rng):
    return [
        ([], 0, 0),
        ([], 10, 3),
        ([(1, 0)], 0, 0),
        ([(1, 0)], 1, 0),
        ([(1, 1)], 1, 1),
        ([(1, 1)], 1, 2),
        ([(2, 3)], 1, 2),
        ([(2, 3)], 2, 2),
        ([(1, 5), (1, 5)], 2, 0),
        ([(1, 5), (1, 6)], 2, 2),
        ([(1, 5), (1, 6)], 2, 3),
        ([(1, 7)], 1, 3),
        ([(1, 7)], 1, 4),
        ([(1, 8)], 1, 1),
        ([(1, 15)], 1, 4),
        ([(1, 15)], 1, 5),
        ([(1, 9), (1, 9)], 2, 0),
        ([(1, 9), (1, 9)], 2, 2),
        ([(1, 9), (1, 9)], 2, 1),
        ([(1, 0), (1, 0)], 2, 1),
        ([(1, 2), (1, 2)], 2, 1),
        ([(1, 3), (1, 3)], 2, 2),
        ([(1, 5), (1, 5), (1, 5)], 3, 2),
        ([(1, 5), (1, 5), (1, 5)], 3, 3),
        ([(1, 6), (1, 9)], 2, 4),
        ([(1, 6), (1, 9)], 2, 3),
        ([(1, 12)], 1, 2),
        ([(1, 12)], 1, 3),
        ([(1, 255)], 1, 8),
        ([(1, 255)], 1, 9),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 300
        B = 500
        budget = 4
        items = [(rng.randint(1, 10), rng.randint(0, 255)) for _ in range(n)]
        out.append((items, B, budget))
    return out
