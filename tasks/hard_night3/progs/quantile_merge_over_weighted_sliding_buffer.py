import random

SPEC = '''
quantile_merge_over_weighted_sliding_buffer(items, queries)

items is a list of (id, value, weight). All ids are unique nonnegative integers,
values are integers from 0 to 10^9, and weights are integers from 1 to 10^9.
queries is a list of operations:
  ('insert', id, value, weight)
  ('delete', id)
  ('quantile', k)

Rules:
- Initially insert all items from items into the buffer.
- 'insert' with an id already present is ignored.
- 'delete' with an id absent from the buffer is a no-op.
- For a quantile query, let the distinct values currently in the buffer be
  v_1 < v_2 < ... < v_r, with w_i the sum of weights of items having value v_i,
  and let C_i = w_1 + ... + w_i.
- The answer for k in [0, 1000] is (v_i, i), where i is the smallest index such
  that 1000 * C_i >= k * (w_1 + ... + w_r).
- The second returned component is the stable 1-based rank of the returned
  distinct value among the distinct values currently in the buffer. Ties in
  value have the same rank.
- If the buffer is empty, the answer is None.
- Return a list containing one answer per 'quantile' query, in query order.
  Non-quantile queries produce no output.

Input size limits:
- len(items) <= 40000.
- len(queries) <= 110000.
- Total inserts + deletes + quantile queries <= 150000.
- k is an integer from 0 to 1000.
- The solution must handle the largest sizes in about a second.

Worked example:
items = [(1, 10, 5), (2, 20, 5), (3, 30, 10)]
queries = [('quantile', 500), ('delete', 2), ('quantile', 500)]
Output: [(20, 2), (30, 2)]
'''

ENTRY = "quantile_merge_over_weighted_sliding_buffer"


def brute(items, queries):
    buf = {}
    for id_, value, weight in items:
        if id_ not in buf:
            buf[id_] = (value, weight)

    answers = []
    for op in queries:
        if op[0] == 'insert':
            _, id_, value, weight = op
            if id_ not in buf:
                buf[id_] = (value, weight)
        elif op[0] == 'delete':
            _, id_ = op
            buf.pop(id_, None)
        elif op[0] == 'quantile':
            _, k = op
            if not buf:
                answers.append(None)
                continue
            weights = {}
            for value, weight in buf.values():
                weights[value] = weights.get(value, 0) + weight
            values = sorted(weights)
            total = sum(weights.values())
            cum = 0
            chosen = None
            for i, value in enumerate(values, start=1):
                cum += weights[value]
                if 1000 * cum >= k * total:
                    chosen = (value, i)
                    break
            answers.append(chosen)
    return answers


def gen_small(rng):
    cases = [
        ([], [('quantile', 0), ('quantile', 500), ('quantile', 1000)]),
        ([(1, 7, 3)], [('quantile', 0), ('quantile', 500), ('quantile', 1000)]),
        ([(1, 5, 2), (2, 5, 3), (3, 9, 4)],
         [('quantile', 0), ('quantile', 500), ('quantile', 1000)]),
        ([(1, 1, 1)],
         [('insert', 1, 9, 9), ('delete', 99), ('quantile', 1000)]),
        ([(1, 1, 1), (2, 2, 1)],
         [('delete', 1), ('quantile', 500)]),
        ([(1, 4, 1), (2, 4, 2), (3, 4, 3)],
         [('quantile', 333), ('quantile', 666), ('quantile', 1000)]),
    ]
    while len(cases) < 30:
        n_items = rng.randint(0, 5)
        items = []
        for i in range(n_items):
            items.append((i, rng.randint(0, 4), rng.randint(1, 3)))
        queries = []
        for _ in range(rng.randint(1, 10)):
            r = rng.random()
            if r < 0.35:
                id_ = 100 + rng.randint(0, 20)
                queries.append(('insert', id_, rng.randint(0, 4), rng.randint(1, 3)))
            elif r < 0.65:
                queries.append(('delete', rng.randint(-1, 120)))
            else:
                queries.append(('quantile', rng.randint(0, 1000)))
        cases.append((items, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        items = []
        live = []
        next_id = 0
        for _ in range(40000):
            id_ = next_id
            next_id += 1
            items.append((id_, rng.randint(0, 10 ** 9), rng.randint(1, 10 ** 9)))
            live.append(id_)

        queries = []
        for _ in range(110000):
            r = rng.random()
            if r < 0.35:
                id_ = next_id
                next_id += 1
                queries.append(('insert', id_, rng.randint(0, 10 ** 9), rng.randint(1, 10 ** 9)))
                live.append(id_)
            elif r < 0.65:
                if live:
                    idx = rng.randrange(len(live))
                    id_ = live.pop(idx)
                    queries.append(('delete', id_))
                else:
                    queries.append(('delete', 10 ** 9 + len(queries)))
            else:
                queries.append(('quantile', rng.randint(0, 1000)))

        cases.append((items, queries))
    return cases
