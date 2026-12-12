SPEC = '''
sliding_rank_delete_quantile_amortized(ops, queries)

Maintain a sliding multiset of integer values with positive integer weights under insert and delete operations, and answer weighted quantile and rank queries exactly.

ops is a list of (op, value, weight) tuples. op is either "insert" or "delete". value is an int, weight is a positive int. Deletes are valid: the deleted weight never exceeds the currently present weight of that value.

queries is a list of query tuples:
- ("quantile", q): q is a float in [0, 1]. Return the smallest value v such that the sum of weights of all values <= v is at least q * total_weight. If the multiset is empty, return None.
- ("rank", x): x is an int. Return the sum of weights of all values strictly less than x.

Return a list of answers in the same order as queries.

Input limits: ops length up to 150000, queries length up to 25000, values up to 10^9, weights up to 10^9, total weight up to about 10^14. The solution must handle these sizes in about a second.

Worked example:
ops = [("insert", 5, 2), ("insert", 10, 3), ("insert", 20, 1)]
queries = [("quantile", 0.5), ("quantile", 1.0), ("rank", 10)]
total_weight = 6.
CDF: <=5 gives 2, <=10 gives 5, <=20 gives 6.
For q=0.5, target=3, so the answer is 10.
For q=1.0, target=6, so the answer is 20.
rank(10) is the weight strictly below 10, namely 2.
Return [10, 20, 2].
'''

ENTRY = "sliding_rank_delete_quantile_amortized"

def brute(ops, queries):
    counts = {}
    for op, value, weight in ops:
        if op == "insert":
            counts[value] = counts.get(value, 0) + weight
        elif op == "delete":
            counts[value] = counts.get(value, 0) - weight
            if counts[value] == 0:
                del counts[value]
        else:
            raise ValueError("bad op")

    answers = []
    for query in queries:
        if query[0] == "quantile":
            q = query[1]
            total = sum(counts.values())
            if total == 0:
                answers.append(None)
                continue
            target = q * total
            cum = 0
            chosen = None
            for value in sorted(counts):
                cum += counts[value]
                if cum >= target:
                    chosen = value
                    break
            if chosen is None:
                chosen = max(counts)
            answers.append(chosen)
        elif query[0] == "rank":
            x = query[1]
            answers.append(sum(w for v, w in counts.items() if v < x))
        else:
            raise ValueError("bad query")
    return answers

def gen_small(rng):
    cases = [
        ([], [("quantile", 0.5), ("rank", 5)]),
        ([("insert", 7, 4)], [("quantile", 0.0), ("quantile", 0.5), ("quantile", 1.0), ("rank", 7), ("rank", 8)]),
        ([("insert", 5, 2), ("insert", 5, 3), ("insert", 9, 1)], [("quantile", 0.5), ("quantile", 0.9), ("rank", 5), ("rank", 6)]),
        ([("insert", 0, 1), ("insert", 10**9, 1)], [("quantile", 0.5), ("quantile", 0.75), ("rank", 10**9)]),
        ([("insert", 3, 2), ("delete", 3, 2)], [("quantile", 0.5), ("rank", 4)]),
        ([("insert", 4, 5), ("delete", 4, 2)], [("quantile", 0.5), ("rank", 4), ("rank", 5)]),
        ([("insert", 2, 1), ("insert", 2, 2), ("insert", 3, 1)], [("quantile", 1.0), ("rank", 3)]),
        ([("insert", 10, 2), ("insert", 20, 3)], [("rank", 10), ("rank", 11), ("rank", 20), ("rank", 21)]),
    ]

    while len(cases) < 30:
        ops = []
        counts = {}
        for _ in range(rng.randint(0, 12)):
            if counts and rng.random() < 0.35:
                value = rng.choice(list(counts))
                weight = rng.randint(1, counts[value])
                ops.append(("delete", value, weight))
                counts[value] -= weight
                if counts[value] == 0:
                    del counts[value]
            else:
                value = rng.choice([0, 1, 5, 10, 100, 10**9])
                weight = rng.randint(1, 5)
                ops.append(("insert", value, weight))
                counts[value] = counts.get(value, 0) + weight

        queries = []
        for _ in range(rng.randint(1, 5)):
            if rng.random() < 0.6:
                queries.append(("quantile", rng.choice([0.0, 0.25, 0.5, 0.75, 1.0])))
            else:
                queries.append(("rank", rng.choice([-1, 0, 5, 10, 100, 10**9, 10**9 + 1])))
        cases.append((ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        counts = {}
        for _ in range(140000):
            if counts and rng.random() < 0.45:
                value = rng.choice(list(counts))
                weight = rng.randint(1, counts[value])
                ops.append(("delete", value, weight))
                counts[value] -= weight
                if counts[value] == 0:
                    del counts[value]
            else:
                value = rng.randint(0, 500)
                weight = rng.randint(1, 10**9)
                ops.append(("insert", value, weight))
                counts[value] = counts.get(value, 0) + weight

        queries = []
        for _ in range(20000):
            if rng.random() < 0.6:
                queries.append(("quantile", rng.choice([0.0, 0.1, 0.25, 0.5, 0.75, 0.9, 1.0])))
            else:
                queries.append(("rank", rng.randint(-10, 510)))
        cases.append((ops, queries))
    return cases
