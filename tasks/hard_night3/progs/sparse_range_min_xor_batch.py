SPEC = '''
sparse_range_min_xor_batch(a, budget, queries)

You are given an array a of n nonnegative integers, an integer budget, and a list of inclusive 0-based queries (l, r).

Choose nonnegative integer weights w_i for every index i in [0, n-1] such that sum(w_i) <= budget. Define b_i = a_i XOR w_i. For a query (l, r), compute XOR of b_i for i in [l, r]. The answer for that query is the minimum possible XOR value over all valid weight assignments.

Return a list of integers, one per query, in the same order as queries.

Input limits:
- 0 <= n <= 150000
- 0 <= len(queries) <= 150000
- 0 <= a_i, budget <= 2^64 - 1
- 0 <= l <= r <= n - 1
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 4]
budget = 1
queries = [(0, 2)]
Output: [6]
Reason: the XOR of a over [0, 2] is 7. With budget 1, the only useful nonzero weight is 1, so the XOR of weights can be 0 or 1. The best choice gives 7 XOR 1 = 6.
'''

ENTRY = "sparse_range_min_xor_batch"

def brute(a, budget, queries):
    import itertools
    n = len(a)
    answers = []
    for query in queries:
        l, r = query
        best = None
        for w in itertools.product(range(budget + 1), repeat=n):
            if sum(w) > budget:
                continue
            b = [a[i] ^ w[i] for i in range(n)]
            value = 0
            for i in range(l, r + 1):
                value ^= b[i]
            if best is None or value < best:
                best = value
        answers.append(best)
    return answers

def gen_small(rng):
    tuples = [
        ([], 0, []),
        ([0], 0, [(0, 0)]),
        ([7], 0, [(0, 0)]),
        ([7], 3, [(0, 0)]),
        ([1, 1], 0, [(0, 1)]),
        ([1, 2, 4], 1, [(0, 2)]),
        ([5, 5, 5], 2, [(0, 2)]),
        ([3, 6, 9], 2, [(0, 2), (0, 1)]),
        ([0, 0, 0, 0], 2, [(0, 3)]),
        ([9, 3, 5, 1], 1, [(1, 2), (0, 3)]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 4)
        budget = rng.randint(0, 2)
        a = [rng.randint(0, 7) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 2)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        tuples.append((a, budget, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 150000
        a = [rng.getrandbits(64) for _ in range(n)]
        budget = rng.getrandbits(64)
        queries = []
        for _ in range(150000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        tuples.append((a, budget, queries))
    return tuples
