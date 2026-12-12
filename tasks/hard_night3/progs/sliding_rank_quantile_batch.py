from fractions import Fraction

SPEC = '''
sliding_rank_quantile_batch(ops, queries)

ops is a list of up to 20000 operations. Each operation is a tuple
("add", x, w) or ("remove", x, w), where x is an integer in [-10**9, 10**9]
and w is a positive integer in [1, 10**9]. A remove operation is guaranteed
to be valid: the current weight at x is at least w.

queries is a list of up to 20000 floats q in [0, 1].

After applying all operations, compute the exact weighted quantile for each
query. Let W be the sum of all remaining weights. For a value x, let
CDF(x) be the sum of weights of all values y <= x. Interpret q as the exact
rational number Fraction(q). The answer for q is the smallest value x such
that CDF(x) >= Fraction(q) * W. Ties in cumulative weight are resolved by
choosing the smaller value (stable rank). If the multiset is empty, the
answer for every query is None.

Return a list with the same length as queries.

Limits: len(ops) <= 20000, len(queries) <= 20000, x in [-10**9, 10**9],
w in [1, 10**9], q in [0, 1]. The solution must handle the largest sizes in
about a second.

Worked example:
ops = [("add", 1, 2), ("add", 2, 2), ("add", 3, 1)]
queries = [0, 0.5, 0.75, 1]
W = 5. CDF(1) = 2, CDF(2) = 4, CDF(3) = 5.
Answers: q=0 -> 1; q=0.5 -> 2; q=0.75 -> 2; q=1 -> 3.
Return [1, 2, 2, 3].
'''

ENTRY = "sliding_rank_quantile_batch"

def brute(ops, queries):
    weights = {}
    for op in ops:
        kind, x, w = op
        if kind == "add":
            weights[x] = weights.get(x, 0) + w
        elif kind == "remove":
            weights[x] = weights.get(x, 0) - w
            if weights[x] == 0:
                del weights[x]
        else:
            raise ValueError("unknown op")

    if not weights:
        return [None for _ in queries]

    keys = sorted(weights)
    total = sum(weights.values())
    cumulative = []
    running = 0
    for key in keys:
        running += weights[key]
        cumulative.append(running)

    answers = []
    for q in queries:
        if q < 0 or q > 1:
            raise ValueError("q out of range")
        target = Fraction(q) * total
        answer = keys[-1]
        for key, cdf in zip(keys, cumulative):
            if cdf >= target:
                answer = key
                break
        answers.append(answer)
    return answers

def gen_small(rng):
    cases = [
        ([], [0.5]),
        ([], []),
        ([("add", 5, 3)], [0, 0.5, 1]),
        ([("add", 1, 1), ("add", 2, 1)], [0, 0.5, 1]),
        ([("add", 1, 2), ("add", 2, 2)], [0.5, 0.75]),
        ([("add", 1, 5), ("remove", 1, 2)], [0.5]),
        ([("add", 7, 4), ("remove", 7, 4)], [0.5]),
        ([("add", -10, 1), ("add", 10, 1)], [0.5]),
        ([("add", -10**9, 1), ("add", 10**9, 1)], [0.5]),
        ([("add", 3, 1), ("add", 3, 2), ("add", 4, 1)], [0.25, 0.5, 0.75, 1]),
        ([("add", 0, 10)], [0, 0.1, 0.9, 1]),
        ([("add", 2, 1), ("add", 2, 1), ("add", 2, 1)], [1 / 3, 2 / 3, 1]),
    ]
    for _ in range(15):
        weights = {}
        ops = []
        for _ in range(rng.randint(0, 6)):
            x = rng.randint(-3, 3)
            w = rng.randint(1, 3)
            ops.append(("add", x, w))
            weights[x] = weights.get(x, 0) + w
        for _ in range(rng.randint(0, len(ops))):
            if not weights:
                break
            x = rng.choice(list(weights))
            w = rng.randint(1, weights[x])
            ops.append(("remove", x, w))
            weights[x] -= w
            if weights[x] == 0:
                del weights[x]
        queries = [rng.random() for _ in range(rng.randint(1, 3))]
        cases.append((ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        values = [rng.randint(-1000, 1000) for _ in range(15000)]
        weights = [rng.randint(1, 100) for _ in range(15000)]
        ops = [("add", v, w) for v, w in zip(values, weights)]
        ops += [("remove", v, w) for v, w in zip(values[:5000], weights[:5000])]
        queries = [rng.random() for _ in range(20000)]
        cases.append((ops, queries))
    return cases
