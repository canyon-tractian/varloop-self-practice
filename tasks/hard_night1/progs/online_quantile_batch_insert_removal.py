SPEC = '''online_quantile_batch_insert_removal: maintain a multiset under online inserts and deletes and answer batched kth-smallest rank queries.

Function signature:
    online_quantile_batch_insert_removal(events)

`events` is a list of tuples. Each event is exactly one of:
    ('I', value): insert one occurrence of integer `value`.
    ('D', value): delete one occurrence of integer `value`. Deletes are guaranteed to find at least one occurrence.
    ('Q', ks): a batch query. `ks` is a list of integers. Append one answer for each element of `ks`, in order, to the output.

Return value:
    A list of answers for all `('Q', ks)` events, in event order and within each batch in `ks` order.
    For each query integer `k`, answer the `k`th smallest value of the current multiset, using 1-based ranks. If `k` is not a non-boolean integer, or `k < 1`, or `k > current multiset size`, answer `None`.

Rules:
    Events are processed left to right. A query batch sees only events before it.
    Duplicates are counted separately. Deleting a value removes one occurrence.
    The output must be deterministic: the same `events` always produce the same list.

Input size limits:
    `events` length is at most 60,000.
    The total number of integers across all `('Q', ks)` batches is at most 120,000.
    `value` is an integer in `[0, 1000000]`.
    Each `k` is an integer in `[-1000000000, 1000000000]`.
    Deletes are always valid.
    The largest inputs must be handled in about a second.

Worked example:
    events = [('I', 5), ('I', 1), ('I', 5), ('D', 5), ('I', 3), ('Q', [1, 2, 3, 4, 0]), ('I', 9), ('Q', [1, 4])]
    After the first five events the multiset is {1, 3, 5}.
    The first batch returns [1, 3, 5, None, None].
    Inserting 9 makes the multiset {1, 3, 5, 9}.
    The second batch returns [1, 9].
    Return value: [1, 3, 5, None, None, 1, 9]
'''

ENTRY = "online_quantile_batch_insert_removal"

def brute(events):
    counts = {}
    answers = []
    for event in events:
        kind = event[0]
        if kind == 'I':
            value = event[1]
            counts[value] = counts.get(value, 0) + 1
        elif kind == 'D':
            value = event[1]
            counts[value] = counts.get(value, 0) - 1
            if counts[value] == 0:
                del counts[value]
        elif kind == 'Q':
            values = []
            for value, count in counts.items():
                values.extend([value] * count)
            values.sort()
            for k in event[1]:
                if isinstance(k, bool) or not isinstance(k, int) or k < 1 or k > len(values):
                    answers.append(None)
                else:
                    answers.append(values[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([],),
        (([('Q', [1, 2, 0, -1])],),),
        (([('I', 5), ('Q', [1, 2])],),),
        (([('I', 5), ('I', 5), ('I', 3), ('Q', [1, 2, 3])],),),
        (([('I', 7), ('D', 7), ('Q', [1])],),),
        (([('I', 10), ('I', 1), ('I', 9), ('D', 9), ('Q', [1, 2])],),),
        (([('I', 0), ('I', 1000000000), ('Q', [1, 2])],),),
        (([('I', 4), ('I', 4), ('I', 4), ('D', 4), ('Q', [1, 2, 3])],),),
        (([('I', 2), ('I', 2), ('I', 2), ('I', 2), ('Q', [1, 2, 3, 4, 5])],),),
        (([('I', 1), ('I', 2), ('I', 3), ('I', 4), ('Q', [2, 3])],),),
        (([('I', 8), ('I', 8), ('I', 8), ('D', 8), ('I', 8), ('Q', [1, 2, 3])],),),
        (([('I', 100), ('I', 200), ('D', 100), ('I', 150), ('Q', [1, 2, 3])],),),
        (([('I', 5), ('Q', [])],),),
    ]
    while len(cases) < 30:
        events = []
        counts = {}
        size = 0
        for _ in range(rng.randint(0, 10)):
            r = rng.random()
            if r < 0.35:
                ks = [rng.randint(-1, size + 2) for _ in range(rng.randint(0, 4))]
                events.append(('Q', ks))
            elif r < 0.65 and counts:
                v = rng.choice(list(counts))
                events.append(('D', v))
                counts[v] -= 1
                size -= 1
                if counts[v] == 0:
                    del counts[v]
            else:
                v = rng.randint(0, 5)
                events.append(('I', v))
                counts[v] = counts.get(v, 0) + 1
                size += 1
        cases.append((events,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        events = []
        counts = {}
        keys = []
        size = 0
        for _ in range(30000):
            if counts and rng.random() < 0.45:
                v = rng.choice(keys)
                if counts.get(v, 0) > 0:
                    events.append(('D', v))
                    counts[v] -= 1
                    size -= 1
                    if counts[v] == 0:
                        del counts[v]
                    continue
            nv = rng.randint(0, 1000000)
            events.append(('I', nv))
            if nv not in counts:
                counts[nv] = 1
                keys.append(nv)
            else:
                counts[nv] += 1
            size += 1
        for _ in range(30000):
            ks = [rng.randint(-5, size + 5) for _ in range(4)]
            events.append(('Q', ks))
        cases.append((events,))
    return cases
