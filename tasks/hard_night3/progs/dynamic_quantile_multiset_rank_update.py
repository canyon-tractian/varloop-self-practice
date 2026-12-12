import random

SPEC = '''
dynamic_quantile_multiset_rank_update(ops, queries)

ops is a list of operations, processed in order. Each operation is a tuple:
  ('insert', value)  -- add one occurrence of value
  ('delete', value)  -- remove one occurrence of value, choosing the occurrence with the smallest insertion time; if none exists, do nothing

value is an integer. The insertion time of an occurrence is the 0-based index of the insert operation that created it.

queries is a list of ('kth', k, w). For each query, consider currently present occurrences whose insertion time is within the last w operations, i.e. insertion_time >= len(ops) - w. Find the kth smallest value among those occurrences, using 1-based k. If k < 1 or fewer than k such occurrences exist, return None. Otherwise return that value.

Return a list with one result per query, in query order.

Limits: len(ops) <= 25000, len(queries) <= 2000, values are integers in [0, 10^9], w is a nonnegative integer. A correct solution must handle the largest inputs in about one second.

Example:
ops = [('insert', 5), ('insert', 3), ('insert', 5), ('delete', 5)]
queries = [('kth', 1, 10), ('kth', 2, 10), ('kth', 3, 10)]
The delete removes the value-5 occurrence created at time 0. Remaining occurrences are value 3 at time 1 and value 5 at time 2.
Return [3, 5, None].
'''

ENTRY = "dynamic_quantile_multiset_rank_update"


def brute(ops, queries):
    occurrences = []  # list of [value, insertion_time]
    for i, op in enumerate(ops):
        kind = op[0]
        value = op[1]
        if kind == 'insert':
            occurrences.append([value, i])
        elif kind == 'delete':
            best_idx = None
            best_time = None
            for idx, (v, t) in enumerate(occurrences):
                if v == value and (best_time is None or t < best_time):
                    best_time = t
                    best_idx = idx
            if best_idx is not None:
                del occurrences[best_idx]
    n = len(ops)
    out = []
    for query in queries:
        _, k, w = query
        if not isinstance(k, int) or k < 1:
            out.append(None)
            continue
        threshold = n - w
        vals = [v for v, t in occurrences if t >= threshold]
        vals.sort()
        if k > len(vals):
            out.append(None)
        else:
            out.append(vals[k - 1])
    return out


def gen_small(rng):
    cases = [
        ([], []),
        ([], [('kth', 1, 0)]),
        ([('insert', 7)], [('kth', 1, 0)]),
        ([('insert', 7)], [('kth', 1, 1)]),
        ([('insert', 7)], [('kth', 2, 1)]),
        ([('insert', 5), ('insert', 5), ('insert', 5)], [('kth', 1, 10), ('kth', 2, 10), ('kth', 3, 10), ('kth', 4, 10)]),
        ([('insert', 3), ('insert', 1), ('insert', 2)], [('kth', 1, 10), ('kth', 2, 10), ('kth', 3, 10)]),
        ([('insert', 9), ('delete', 9)], [('kth', 1, 10)]),
        ([('delete', 4)], [('kth', 1, 10)]),
        ([('insert', 0), ('insert', 10**9)], [('kth', 1, 10), ('kth', 2, 10)]),
        ([('insert', 5), ('insert', 5), ('delete', 5)], [('kth', 1, 10), ('kth', 2, 10)]),
        ([('insert', 5), ('insert', 5), ('delete', 5), ('delete', 5)], [('kth', 1, 10)]),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('delete', 2)], [('kth', 1, 10), ('kth', 2, 10), ('kth', 3, 10)]),
        ([('insert', 8), ('insert', 8), ('insert', 8), ('delete', 8), ('delete', 8)], [('kth', 1, 10), ('kth', 2, 10)]),
        ([('insert', 4), ('insert', 4), ('insert', 4)], [('kth', 1, 1), ('kth', 2, 1), ('kth', 3, 1)]),
        ([('insert', 1), ('insert', 2), ('insert', 3)], [('kth', 1, 1), ('kth', 2, 1), ('kth', 3, 1)]),
        ([('insert', 1), ('insert', 2), ('insert', 3)], [('kth', 1, 2), ('kth', 2, 2), ('kth', 3, 2)]),
        ([('insert', 1), ('insert', 2), ('insert', 3)], [('kth', 1, 3), ('kth', 2, 3), ('kth', 3, 3)]),
        ([('insert', 6), ('insert', 6), ('insert', 6), ('insert', 6)], [('kth', 2, 2), ('kth', 3, 2), ('kth', 4, 2)]),
        ([('insert', 2), ('insert', 2), ('insert', 2), ('insert', 2)], [('kth', 1, 1), ('kth', 2, 1), ('kth', 3, 1)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        ops = []
        for _ in range(n):
            if rng.random() < 0.65 or not ops:
                ops.append(('insert', rng.randint(0, 5)))
            else:
                ops.append(('delete', rng.randint(0, 5)))
        m = rng.randint(0, 4)
        queries = []
        for _ in range(m):
            queries.append(('kth', rng.randint(1, 5), rng.randint(0, 6)))
        cases.append((ops, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 25000
        ops = []
        for _ in range(n):
            if rng.random() < 0.68:
                ops.append(('insert', rng.randint(0, 999)))
            else:
                ops.append(('delete', rng.randint(0, 999)))
        m = 2000
        queries = []
        for _ in range(m):
            queries.append(('kth', rng.randint(1, 30), rng.randint(1, 8000)))
        cases.append((ops, queries))
    return cases
