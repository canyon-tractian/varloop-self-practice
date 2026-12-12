SPEC = '''
xor_bounded_weighted_knapsack_pack(items, capacity, xor_low, xor_high)

items is a list of tuples (weight, value, key). Each item may be used at most once.
Choose a subset of items such that:
  - the sum of chosen weights is <= capacity;
  - the bitwise xor of the chosen keys (empty subset xor is 0) satisfies xor_low <= xor <= xor_high;
  - the sum of chosen values is maximized.

Return the maximum achievable value as an integer. If no subset satisfies the constraints, return -1.
Values are nonnegative, so -1 is unambiguous.

Limits:
  - 0 <= len(items) <= 50;
  - 0 <= capacity <= 60;
  - 0 <= weight <= 10;
  - 0 <= value <= 1000;
  - 0 <= key <= 4095;
  - 0 <= xor_low <= xor_high <= 4095.
The largest allowed inputs have len(items) = 50, capacity = 60, and keys up to 4095; a correct solution must handle all three largest cases in about a second.

Worked example:
xor_bounded_weighted_knapsack_pack(
    [(2, 10, 1), (3, 20, 2), (4, 30, 3), (1, 5, 4)],
    5, 0, 7
) == 35
The optimal subset is indices [2, 3]: weight 4 + 1 = 5, xor 3 ^ 4 = 7, value 30 + 5 = 35.
'''

ENTRY = "xor_bounded_weighted_knapsack_pack"

def brute(items, capacity, xor_low, xor_high):
    import itertools
    n = len(items)
    best = None
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            weight = 0
            value = 0
            x = 0
            for i in idxs:
                w, v, k = items[i]
                weight += w
                value += v
                x ^= k
            if weight <= capacity and xor_low <= x <= xor_high:
                if best is None or value > best:
                    best = value
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 0, 0, 0),
        ([], 10, 1, 5),
        ([], 10, 0, 4095),
        ([(1, 5, 3)], 0, 0, 0),
        ([(1, 5, 3)], 1, 3, 3),
        ([(1, 5, 3)], 1, 4, 5),
        ([(2, 10, 1), (3, 20, 2), (4, 30, 3), (1, 5, 4)], 5, 0, 7),
        ([(1, 5, 1), (1, 5, 2)], 1, 0, 3),
        ([(0, 7, 4095)], 0, 4095, 4095),
        ([(0, 7, 4095)], 0, 0, 4094),
        ([(10, 100, 0)], 5, 0, 0),
        ([(1, 0, 1), (1, 0, 2)], 2, 3, 3),
        ([(1, 3, 1), (1, 4, 1)], 2, 0, 0),
        ([(2, 1, 5), (2, 2, 5)], 4, 0, 0),
        ([(1, 9, 7), (1, 8, 8)], 2, 15, 15),
        ([(1, 9, 7), (1, 8, 8)], 2, 14, 14),
        ([(3, 100, 0), (3, 100, 0)], 6, 0, 0),
        ([(1, 1, 0)], 1, 1, 1),
        ([(1, 1, 0)], 1, 0, 0),
        ([(5, 50, 9)], 5, 9, 9),
        ([(5, 50, 9)], 5, 8, 8),
        ([(1, 2, 0), (1, 3, 0), (1, 4, 0)], 3, 0, 0),
        ([(1, 2, 1), (1, 3, 2), (1, 4, 3)], 3, 0, 0),
        ([(1, 2, 1), (1, 3, 2), (1, 4, 3)], 3, 1, 1),
    ]
    for _ in range(10):
        n = rng.randint(0, 7)
        items = []
        for _ in range(n):
            items.append((rng.randint(0, 3), rng.randint(0, 20), rng.randint(0, 15)))
        a = rng.randint(0, 15)
        b = rng.randint(0, 15)
        low, high = (a, b) if a <= b else (b, a)
        cases.append((items, rng.randint(0, 8), low, high))
    return cases

def gen_large(rng):
    cases = []
    for idx in range(3):
        items = []
        for _ in range(50):
            items.append((rng.randint(1, 10), rng.randint(0, 1000), rng.randint(0, 4095)))
        if idx == 0:
            low, high = 0, 4095
        elif idx == 1:
            low, high = 100, 200
        else:
            low, high = 0, 0
        cases.append((items, 60, low, high))
    return cases
