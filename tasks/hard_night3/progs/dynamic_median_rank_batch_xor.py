SPEC = '''
dynamic_median_rank_batch_xor(initial, ops, queries)

initial: list of [value, weight], where value is an int and weight is a positive int.
ops: list of ["add", value, weight] or ["remove", value, weight], applied in order.
     Removes are always valid.
queries: list of ["median"] or ["xor_rank", values], where values is a list of ints.

Return a list of answers in query order:
- ["median"] returns the weighted median: the smallest value v such that the total
  weight of values <= v is at least half of the total weight. If the multiset is
  empty, return None.
- ["xor_rank", values] returns the XOR of rank(v) for each v in values, where
  rank(v) is the number of distinct present values strictly less than v.

Limits: len(initial) <= 4000, len(ops) <= 25000, len(queries) <= 4000,
len(values) <= 500 per xor_rank query, values in [-10^9, 10^9],
weights in [1, 10^6], total weight <= 10^10.
The solution must handle the largest sizes in about one second.

Example:
initial = [[5, 1], [1, 2], [9, 1]]
ops = [["add", 5, 1], ["remove", 1, 1]]
queries = [["median"], ["xor_rank", [1, 5, 9]]]
returns [5, 3]
'''

ENTRY = "dynamic_median_rank_batch_xor"


def brute(initial, ops, queries):
    weights = {}
    for value, weight in initial:
        weights[value] = weights.get(value, 0) + weight

    for op in ops:
        if op[0] == "add":
            value, weight = op[1], op[2]
            weights[value] = weights.get(value, 0) + weight
        else:
            value, weight = op[1], op[2]
            weights[value] -= weight
            if weights[value] == 0:
                del weights[value]

    distinct = sorted(weights)
    total = sum(weights.values())
    answers = []

    for query in queries:
        if query[0] == "median":
            if not weights:
                answers.append(None)
                continue
            cumulative = 0
            median = None
            for value in distinct:
                cumulative += weights[value]
                if 2 * cumulative >= total:
                    median = value
                    break
            answers.append(median)
        else:
            xor_value = 0
            for value in query[1]:
                rank = 0
                for present in distinct:
                    if present < value:
                        rank += 1
                    else:
                        break
                xor_value ^= rank
            answers.append(xor_value)

    return answers


def gen_small(rng):
    cases = [
        ([], [], [["median"], ["xor_rank", [1, 2, 3]]]),
        ([[5, 2]], [], [["median"], ["xor_rank", [5, 6]]]),
        ([[1, 1], [1, 2], [2, 1]], [], [["median"]]),
        ([[1, 5], [2, 5], [3, 5]], [], [["median"]]),
        ([[-100, 1], [100, 1]], [], [["median"], ["xor_rank", [-100, 0, 100]]]),
        ([[0, 1]], [["add", 0, 2], ["remove", 0, 2]], [["median"]]),
        ([[3, 1], [3, 1], [7, 1]], [["remove", 3, 1]], [["median"], ["xor_rank", [3, 7]]]),
        ([[9, 4], [1, 4], [5, 4]], [], [["median"], ["xor_rank", [1, 5, 9]]]),
        ([[2, 1], [2, 1], [2, 1]], [], [["median"], ["xor_rank", [2, 3]]]),
        ([[-5, 2], [5, 2]], [["add", 0, 1]], [["median"], ["xor_rank", [-5, 0, 5]]]),
    ]

    while len(cases) < 30:
        initial = [
            [rng.randint(-3, 3), rng.randint(1, 3)]
            for _ in range(rng.randint(0, 6))
        ]
        current = {}
        for value, weight in initial:
            current[value] = current.get(value, 0) + weight

        ops = []
        for _ in range(rng.randint(0, 8)):
            if current and rng.random() < 0.45:
                value = rng.choice(list(current))
                weight = rng.randint(1, current[value])
                ops.append(["remove", value, weight])
                current[value] -= weight
                if current[value] == 0:
                    del current[value]
            else:
                value = rng.randint(-3, 3)
                weight = rng.randint(1, 3)
                ops.append(["add", value, weight])
                current[value] = current.get(value, 0) + weight

        queries = []
        for _ in range(rng.randint(1, 4)):
            if rng.random() < 0.5:
                queries.append(["median"])
            else:
                queries.append(["xor_rank", [rng.randint(-4, 4) for _ in range(rng.randint(1, 5))]])

        cases.append((initial, ops, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        initial = [
            [rng.randint(-10**9, 10**9), rng.randint(1, 1000)]
            for _ in range(4000)
        ]

        current = {}
        for value, weight in initial:
            current[value] = current.get(value, 0) + weight

        ops = []
        for _ in range(25000):
            if current and rng.random() < 0.35:
                value = rng.choice(list(current))
                weight = rng.randint(1, min(1000, current[value]))
                ops.append(["remove", value, weight])
                current[value] -= weight
                if current[value] == 0:
                    del current[value]
            else:
                value = rng.randint(-10**9, 10**9)
                weight = rng.randint(1, 1000)
                ops.append(["add", value, weight])
                current[value] = current.get(value, 0) + weight

        queries = []
        for _ in range(4000):
            if rng.random() < 0.15:
                queries.append(["median"])
            else:
                queries.append([
                    "xor_rank",
                    [rng.randint(-10**9, 10**9) for _ in range(500)],
                ])

        cases.append((initial, ops, queries))

    return cases
