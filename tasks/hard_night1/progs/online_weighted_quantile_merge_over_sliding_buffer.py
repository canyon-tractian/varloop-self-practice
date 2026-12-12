SPEC = '''
online_weighted_quantile_merge_over_sliding_buffer(operations, queries)

You are given a sliding buffer that supports appends at the right end and removals from the left end. Each buffered item is a pair (value, weight), where value is an integer and weight is a positive integer.

Operations are tuples:
- ('push', value, weight): append (value, weight) to the right end of the buffer.
- ('pop',): remove and discard the leftmost buffered item. If the buffer is empty, this is a no-op.

Queries are tuples:
- ('quantile', p): return the weighted p-quantile of the current buffer, or None if the buffer is empty.
- ('total',): return the sum of weights in the current buffer.
- ('size',): return the number of buffered items.

The weighted p-quantile is defined as follows. Let total be the sum of all buffered weights. Sort the distinct values ascending. For each value v, let prefix(v) be the sum of weights of all buffered items with value <= v. The p-quantile is the smallest value v such that prefix(v) >= p * total. For p = 0 this is the minimum value; for p = 1 this is the maximum value. Equal values are merged by summing their weights.

Return a list containing one answer per query, in query order.

Input limits: len(operations) <= 120000, len(queries) <= 120000, value is an integer in [-1000000000, 1000000000], weight is an integer in [1, 1000000000], p is a float with 0 <= p <= 1, and the buffer never holds more than 120000 items. The solution must handle the largest sizes in about a second.

Worked example:
operations = [('push', 5, 2), ('push', 1, 1), ('push', 5, 3), ('pop',)]
queries = [('quantile', 0.5), ('total',), ('size',)]
After the pushes the buffer is [(5, 2), (1, 1), (5, 3)]. The pop removes (5, 2), leaving [(1, 1), (5, 3)]. The total weight is 4. The smallest value whose prefix weight is at least 0.5 * 4 = 2 is 5. The return value is [5, 4, 2].
'''

ENTRY = "online_weighted_quantile_merge_over_sliding_buffer"

def brute(operations, queries):
    buf = []
    answers = []
    for op in operations:
        if op[0] == 'push':
            buf.append((op[1], op[2]))
        elif op[0] == 'pop':
            if buf:
                buf.pop(0)
        else:
            raise ValueError("unknown operation")
    for q in queries:
        if q[0] == 'quantile':
            if not buf:
                answers.append(None)
                continue
            p = q[1]
            total = sum(w for _, w in buf)
            grouped = {}
            for v, w in buf:
                grouped[v] = grouped.get(v, 0) + w
            acc = 0
            ans = None
            for v in sorted(grouped):
                acc += grouped[v]
                if acc >= p * total:
                    ans = v
                    break
            answers.append(ans)
        elif q[0] == 'total':
            answers.append(sum(w for _, w in buf))
        elif q[0] == 'size':
            answers.append(len(buf))
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    return [
        ([], []),
        ([], [('quantile', 0.5)]),
        ([], [('total',), ('size',)]),
        ([('push', 7, 3)], [('quantile', 0.5)]),
        ([('push', 7, 3)], [('quantile', 0.0), ('quantile', 1.0)]),
        ([('push', 2, 1), ('push', 9, 1)], [('quantile', 0.5)]),
        ([('push', 5, 2), ('push', 5, 3)], [('quantile', 0.5), ('total',), ('size',)]),
        ([('push', 1, 1), ('push', 2, 1), ('push', 3, 1)], [('quantile', 0.5)]),
        ([('pop',)], [('quantile', 0.5), ('total',), ('size',)]),
        ([('push', 4, 2), ('pop',)], [('quantile', 0.5), ('total',), ('size',)]),
        ([('push', 4, 2), ('pop',), ('push', 9, 1)], [('quantile', 0.5)]),
        ([('push', -5, 1), ('push', -1, 1), ('push', 3, 1)], [('quantile', 0.5)]),
        ([('push', -1000000000, 1), ('push', 1000000000, 1)], [('quantile', 0.5)]),
        ([('push', 10, 1000000000)], [('quantile', 0.5), ('total',)]),
        ([('push', 1, 1), ('push', 2, 1), ('push', 3, 1), ('push', 4, 1)], [('quantile', 0.25), ('quantile', 0.5), ('quantile', 0.75)]),
        ([('push', 1, 2), ('push', 2, 1), ('push', 3, 1)], [('quantile', 0.5)]),
        ([('push', 1, 1), ('push', 2, 2), ('push', 3, 1)], [('quantile', 0.5)]),
        ([('push', 8, 1), ('push', 8, 1), ('push', 8, 1)], [('quantile', 0.9), ('total',), ('size',)]),
        ([('push', 3, 5), ('push', 1, 1), ('push', 3, 5), ('pop',)], [('quantile', 0.5), ('total',), ('size',)]),
        ([('push', 6, 1), ('push', 6, 1), ('push', 6, 1), ('push', 6, 1)], [('quantile', 0.25), ('quantile', 0.5), ('quantile', 0.75), ('quantile', 1.0)]),
        ([('push', 2, 3), ('push', 4, 1), ('push', 6, 1)], [('quantile', 0.75)]),
        ([('push', 1, 1), ('push', 2, 1), ('push', 3, 1), ('push', 4, 1), ('push', 5, 1)], [('quantile', 0.2), ('quantile', 0.4), ('quantile', 0.6), ('quantile', 0.8)]),
        ([('push', 9, 1), ('pop',), ('push', 9, 1), ('pop',), ('push', 9, 1)], [('quantile', 0.5), ('size',)]),
        ([('push', 7, 4), ('push', 7, 4), ('push', 2, 1)], [('quantile', 0.5), ('total',)]),
        ([('push', 5, 1), ('push', 5, 1), ('push', 5, 1), ('push', 5, 1), ('push', 5, 1)], [('quantile', 0.2), ('quantile', 0.4), ('quantile', 0.6), ('quantile', 0.8), ('quantile', 1.0)]),
        ([('push', -2, 2), ('push', -2, 1), ('push', 2, 1)], [('quantile', 0.5), ('total',)]),
        ([('push', 1, 1), ('push', 2, 1), ('push', 3, 1), ('push', 4, 1), ('push', 5, 1), ('push', 6, 1), ('push', 7, 1), ('push', 8, 1)], [('quantile', 0.5), ('quantile', 0.9)]),
        ([('push', 3, 1), ('push', 1, 1), ('push', 2, 1)], [('quantile', 0.5), ('quantile', 0.99)]),
        ([('push', 10, 1), ('push', 20, 1), ('push', 30, 1), ('pop',), ('push', 40, 1)], [('quantile', 0.5), ('total',), ('size',)]),
        ([('push', 1, 1), ('push', 2, 1), ('push', 3, 1), ('push', 4, 1), ('push', 5, 1), ('push', 6, 1)], [('quantile', 0.0), ('quantile', 1.0), ('total',), ('size',)]),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        operations = []
        for i in range(120000):
            if i < 60000 or rng.random() < 0.45:
                operations.append(('push', rng.randint(-1000000000, 1000000000), rng.randint(1, 1000000000)))
            else:
                operations.append(('pop',))
        queries = []
        for i in range(120000):
            if i == 0:
                queries.append(('quantile', 0.0))
            elif i == 1:
                queries.append(('quantile', 1.0))
            else:
                r = rng.random()
                if r < 0.05:
                    queries.append(('total',))
                elif r < 0.10:
                    queries.append(('size',))
                else:
                    queries.append(('quantile', rng.random()))
        result.append((operations, queries))
    return result
