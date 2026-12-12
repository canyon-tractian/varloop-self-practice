import itertools

SPEC = '''
ternary_vector_covering_set_count(items, target)

items is a list of [weight, vector] pairs. weight is an int in {1, 2}. vector is a list of d ints, each in {0, 1, 2}. target is a list of d ints, each in {0, 1, 2}.

Coordinate-wise xor of trits is addition modulo 3: (x xor y) = (x + y) % 3. Vector xor is coordinate-wise. A covering is any subset of items, including the empty subset. Its xor is the xor of the chosen item vectors.

Return the number of coverings whose xor equals target and whose total weight is the minimum possible total weight. If no covering exists, return 0. Counts may be large; return a Python int.

Input limits: d <= 5, n = len(items) <= 3000, weights are in {1, 2}, and target is always achievable with total weight at most 12. The largest inputs must be handled in about one second.

Worked example:
ternary_vector_covering_set_count([[1, [1, 0]], [2, [1, 1]], [1, [0, 2]]], [1, 2]) == 1
because the minimum weight is 2, achieved only by choosing the first and third items.
'''

ENTRY = "ternary_vector_covering_set_count"

def brute(items, target):
    best = None
    count = 0
    n = len(items)
    for size in range(n + 1):
        for idxs in itertools.combinations(range(n), size):
            weight = 0
            vec = [0 for _ in target]
            for i in idxs:
                weight += items[i][0]
                for j, x in enumerate(items[i][1]):
                    vec[j] = (vec[j] + x) % 3
            if vec == list(target):
                if best is None or weight < best:
                    best = weight
                    count = 1
                elif weight == best:
                    count += 1
    return 0 if best is None else count

def gen_small(rng):
    cases = [
        ([], [0]),
        ([], [1]),
        ([[1, [0]]], [0]),
        ([[1, [0]], [1, [0]]], [0]),
        ([[1, [1]]], [1]),
        ([[1, [1]], [1, [1]]], [1]),
        ([[2, [1]], [1, [1]]], [1]),
        ([[1, [1, 2]], [1, [2, 1]]], [0, 0]),
        ([[1, [2, 2]], [1, [1, 1]]], [0, 0]),
        ([[1, [1, 1, 1]], [1, [1, 1, 1]], [1, [1, 1, 1]]], [0, 0, 0]),
        ([[3, [2, 2, 2]]], [2, 2, 2]),
        ([[1, [0, 0, 0]], [1, [1, 1, 1]], [1, [2, 2, 2]]], [0, 0, 0]),
        ([[2, [2, 2]]], [2, 2]),
    ]
    for _ in range(20):
        d = rng.randint(1, 3)
        n = rng.randint(0, 6)
        items = [
            [rng.randint(1, 2), [rng.randint(0, 2) for _ in range(d)]]
            for _ in range(n)
        ]
        target = [rng.randint(0, 2) for _ in range(d)]
        cases.append((items, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        d = 5
        n = 3000
        target = [rng.randint(0, 2) for _ in range(d)]
        items = [[1, list(target)]]
        for _ in range(n - 1):
            items.append([rng.choice([1, 2]), [rng.randint(0, 2) for _ in range(d)]])
        cases.append((items, target))
    return cases
