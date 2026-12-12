import random

SPEC = '''helix_knapsack_lexicographic_witness(items, capacity, required_value)

items is a list of n tuples (weight, value, key). weight and value are nonnegative integers, and key is a string. capacity and required_value are nonnegative integers.

A selection is a subset of item indices. It is feasible iff the sum of selected weights is at most capacity and the sum of selected values is at least required_value.

Return None if no feasible selection exists. Otherwise return (total_weight, tuple(selected_indices), tuple(keys of selected items in increasing index order)).

Among feasible selections, choose the one with minimal total_weight. If several attain that minimum, choose the one whose tuple of selected keys, in increasing index order, is lexicographically smallest. If still tied, choose the one whose tuple of selected indices is lexicographically smallest.

Input limits: 0 <= n <= 80; 0 <= weight <= 3; 0 <= value <= 20; 0 <= capacity <= 120; 0 <= required_value <= 500; keys are strings of length at most 8. The solution must handle the largest inputs in about one second.

Worked example:
items = [(2, 5, "b"), (3, 8, "a"), (4, 9, "c")]
capacity = 6
required_value = 10
returns (5, (0, 1), ("b", "a"))
'''

ENTRY = "helix_knapsack_lexicographic_witness"

def brute(items, capacity, required_value):
    n = len(items)
    best = None
    for mask in range(1 << n):
        total_weight = 0
        total_value = 0
        indices = []
        keys = []
        for i, item in enumerate(items):
            if (mask >> i) & 1:
                weight, value, key = item
                total_weight += weight
                total_value += value
                indices.append(i)
                keys.append(key)
        if total_weight <= capacity and total_value >= required_value:
            candidate = (total_weight, tuple(keys), tuple(indices))
            if best is None or candidate < best:
                best = candidate
    if best is None:
        return None
    total_weight, keys, indices = best
    return (total_weight, indices, keys)

def gen_small(rng):
    cases = [
        ([], 10, 0),
        ([], 10, 1),
        ([(0, 0, "z")], 0, 0),
        ([(0, 0, "z")], 0, 1),
        ([(5, 10, "a")], 4, 1),
        ([(5, 10, "a")], 5, 10),
        ([(5, 10, "a")], 5, 11),
        ([(1, 1, "m"), (1, 1, "a")], 1, 1),
        ([(1, 1, "a"), (1, 1, "a")], 1, 1),
        ([(2, 5, "b"), (3, 8, "a"), (4, 9, "c")], 6, 10),
        ([(2, 5, "b"), (3, 8, "a"), (4, 9, "c")], 5, 10),
        ([(2, 5, "b"), (3, 8, "a"), (4, 9, "c")], 6, 14),
        ([(1, 10, "a"), (1, 10, "b"), (1, 10, "c")], 2, 20),
        ([(1, 10, "a"), (1, 10, "b"), (1, 10, "c")], 2, 30),
        ([(0, 5, "a"), (0, 5, "b")], 0, 10),
        ([(3, 1, "a"), (3, 1, "b")], 3, 2),
        ([(3, 1, "a"), (3, 1, "b")], 6, 2),
        ([(1, 2, "a"), (2, 3, "b"), (3, 4, "c")], 3, 5),
        ([(1, 2, "a"), (2, 3, "b"), (3, 4, "c")], 3, 6),
        ([(1, 100, "z"), (100, 1, "a")], 100, 100),
        ([(1, 100, "z"), (100, 1, "a")], 100, 101),
        ([(2, 4, "a"), (2, 4, "b"), (2, 4, "c")], 4, 8),
        ([(2, 4, "a"), (2, 4, "b"), (2, 4, "c")], 4, 9),
        ([(1, 1, "a"), (1, 1, "a"), (1, 1, "a")], 2, 2),
        ([(1, 1, "a"), (1, 1, "a"), (1, 1, "a")], 3, 3),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        items = []
        for _ in range(n):
            weight = rng.randint(0, 3)
            value = rng.randint(0, 5)
            key = rng.choice(["a", "b", "c"])
            items.append((weight, value, key))
        capacity = rng.randint(0, 8)
        required_value = rng.randint(0, 15)
        cases.append((items, capacity, required_value))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        items = []
        for i in range(n):
            weight = rng.randint(1, 2)
            value = rng.randint(8, 20)
            key = "k%03d" % i
            items.append((weight, value, key))
        cases.append((items, 120, 500))
    return cases
