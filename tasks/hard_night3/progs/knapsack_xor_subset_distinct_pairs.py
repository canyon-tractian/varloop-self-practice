SPEC = '''
knapsack_xor_subset_distinct_pairs(items, limit, min_pairs)

items is a list of triples (weight, key, cost). A pair consists of two distinct items with the same weight. The cost of a pair is the sum of the two item costs. The key of a pair is the xor of the two item keys. The xor of all chosen pair keys equals the xor of the keys of all chosen items.

Choose a set of disjoint valid pairs with at least min_pairs pairs and with xor of all chosen pair keys strictly below limit. Return the minimum possible total pair cost, or None if no such set exists.

Input limits: 0 <= len(items) <= 120; weights are integers 0..3; keys are integers 0..255; costs are integers 0..1000; limit is an integer 0..128; min_pairs is an integer 0..60. A correct solution must handle the largest inputs in about one second.

Worked example:
items = [(0, 1, 10), (0, 2, 1), (0, 3, 1), (1, 4, 5), (1, 5, 6)]
limit = 2
min_pairs = 1
The cheapest valid pair is items 1 and 2 (weight 0, keys 2 and 3): cost 1 + 1 = 2 and key xor 2 ^ 3 = 1 < 2. Return 2.
'''

ENTRY = "knapsack_xor_subset_distinct_pairs"


def brute(items, limit, min_pairs):
    n = len(items)
    best = None
    for mask in range(1 << n):
        counts = {}
        xor_value = 0
        cost = 0
        for i in range(n):
            if (mask >> i) & 1:
                weight, key, item_cost = items[i]
                counts[weight] = counts.get(weight, 0) + 1
                xor_value ^= key
                cost += item_cost
        if any(count % 2 != 0 for count in counts.values()):
            continue
        pair_count = sum(count // 2 for count in counts.values())
        if xor_value < limit and pair_count >= min_pairs:
            if best is None or cost < best:
                best = cost
    return best


def gen_small(rng):
    tuples = [
        ([], 5, 0),
        ([], 0, 0),
        ([(0, 1, 5)], 5, 0),
        ([(0, 1, 5)], 5, 1),
        ([(0, 1, 5), (0, 1, 7)], 0, 1),
        ([(0, 1, 5), (0, 1, 7)], 1, 1),
        ([(0, 1, 5), (1, 1, 7)], 5, 1),
        ([(0, 1, 5), (0, 2, 1), (0, 3, 1)], 2, 1),
        ([(0, 1, 5), (0, 2, 1), (0, 3, 1)], 1, 1),
        ([(0, 1, 5), (0, 1, 7), (0, 2, 3), (0, 2, 4)], 3, 2),
        ([(0, 0, 9), (0, 0, 8), (1, 0, 7), (1, 0, 6)], 1, 2),
        ([(0, 7, 1), (0, 7, 2), (0, 7, 3), (0, 7, 4)], 8, 2),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 6)
        items = [
            (rng.randint(0, 2), rng.randint(0, 7), rng.randint(0, 5))
            for _ in range(n)
        ]
        limit = rng.randint(0, 8)
        min_pairs = rng.randint(0, n // 2)
        tuples.append((items, limit, min_pairs))
    return tuples


def gen_large(rng):
    cases = []
    for limit, min_pairs in ((1, 10), (64, 30), (128, 60)):
        items = [
            (rng.randint(0, 3), rng.randint(0, 255), rng.randint(1, 100))
            for _ in range(120)
        ]
        cases.append((items, limit, min_pairs))
    return cases
