import math
import random

SPEC = '''
rolling_quantile_with_removals_and_budget(ops, queries, budget)

ops is a list of operations applied in order. Each operation is either
('add', x) or ('remove', x), where x is an integer in [0, 10**9].
The multiset has capacity budget: an add is ignored when the multiset is already
full, and a remove of an absent value is ignored.

queries is a list of (q, theta), where q is a float in [0, 1] and theta is an
integer. For each query, after every operation that leaves a nonempty multiset,
compute the q-quantile of the current multiset as follows: sort the multiset,
let size be its length, let rank be ceil(q * size), clamp rank to [1, size],
and take the rank-th smallest element (1-based). Define the query state as 1
when that quantile is <= theta and 0 otherwise. Ignore empty multisets. Count
crossings as the number of adjacent pairs of consecutive nonempty states whose
values differ.

Return a list of integers, one per query, giving the crossing count.

Input limits: len(ops) <= 200000, len(queries) <= 20000, 0 <= budget <= 100000,
values are integers in [0, 10**9], and q is a float in [0, 1]. The largest
inputs must be handled in about a second.

Worked example:
ops = [('add', 5), ('add', 1), ('remove', 5), ('add', 9)]
queries = [(0.5, 4)]
budget = 10
After the operations the nonempty states are: 0 (quantile 5), 1 (quantile 1),
1 (quantile 1), 1 (quantile 1). There is one crossing, so the return value is
[1].
'''

ENTRY = "rolling_quantile_with_removals_and_budget"


def brute(ops, queries, budget):
    results = []
    for q, theta in queries:
        ms = []
        prev = None
        count = 0
        for op in ops:
            if op[0] == 'add':
                x = op[1]
                if len(ms) < budget:
                    ms.append(x)
            else:
                x = op[1]
                try:
                    ms.remove(x)
                except ValueError:
                    pass
            if ms:
                s = sorted(ms)
                size = len(s)
                rank = math.ceil(q * size)
                rank = max(1, min(size, rank))
                quantile = s[rank - 1]
                state = 1 if quantile <= theta else 0
                if prev is not None and state != prev:
                    count += 1
                prev = state
        results.append(count)
    return results


def gen_small(rng):
    tuples = [
        ([], [(0.5, 0)], 10),
        ([('add', 7)], [(0.5, 7)], 10),
        ([('add', 7)], [(0.5, 6)], 10),
        ([('add', 7)], [(0.0, 7)], 10),
        ([('add', 7)], [(1.0, 6)], 10),
        ([('add', 1), ('add', 1), ('add', 2)], [(0.5, 1)], 10),
        ([('add', 1), ('add', 1), ('add', 2)], [(0.5, 2)], 10),
        ([('add', 5), ('remove', 5)], [(0.5, 5)], 10),
        ([('add', 5), ('remove', 6)], [(0.5, 5)], 10),
        ([('add', 1), ('add', 2), ('add', 3), ('remove', 2)], [(0.5, 2)], 10),
        ([('add', 10), ('add', 20), ('add', 30)], [(0.5, 20)], 10),
        ([('add', 10), ('add', 20), ('add', 30)], [(0.5, 19)], 10),
        ([('add', 1), ('add', 2), ('add', 3), ('add', 4)], [(0.25, 2)], 10),
        ([('add', 1), ('add', 2), ('add', 3), ('add', 4)], [(0.75, 3)], 10),
        ([('add', 1), ('add', 2), ('add', 3), ('add', 4)], [(0.5, 2)], 10),
        ([('add', 1), ('add', 2), ('add', 3), ('add', 4)], [(0.5, 3)], 10),
        ([('add', 1), ('add', 2), ('add', 3), ('add', 4)], [(0.5, 2), (0.5, 3)], 10),
        ([('add', 1), ('add', 2), ('add', 3), ('add', 4)], [(0.5, 2), (0.5, 3)], 2),
        ([('add', 1), ('add', 2), ('add', 3)], [(0.5, 3)], 2),
        ([('add', 1), ('add', 2), ('remove', 1), ('add', 3)], [(0.5, 2)], 2),
        ([('add', 100), ('add', 200), ('add', 300)], [(1.0, 299)], 10),
        ([('add', 100), ('add', 200), ('add', 300)], [(0.0, 101)], 10),
        ([('add', 5), ('add', 5), ('add', 5)], [(0.5, 5)], 10),
        ([('add', 5), ('add', 5), ('add', 5)], [(0.5, 4)], 10),
    ]
    for _ in range(8):
        n = rng.randint(0, 12)
        ops = []
        for _ in range(n):
            if rng.random() < 0.6:
                ops.append(('add', rng.randint(0, 20)))
            else:
                ops.append(('remove', rng.randint(0, 20)))
        queries = [(rng.random(), rng.randint(0, 20)) for _ in range(rng.randint(1, 3))]
        tuples.append((ops, queries, rng.randint(0, 10)))
    return tuples


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 200000
        m = 20000
        budget = 100000
        ops = []
        for _ in range(n):
            if rng.random() < 0.65:
                ops.append(('add', rng.randint(0, 10 ** 9)))
            else:
                ops.append(('remove', rng.randint(0, 10 ** 9)))
        queries = [(rng.random(), rng.randint(0, 10 ** 9)) for _ in range(m)]
        out.append((ops, queries, budget))
    return out
