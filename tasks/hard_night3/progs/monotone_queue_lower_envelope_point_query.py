import collections

SPEC = '''
monotone_queue_lower_envelope_point_query(operations)

Maintain a multiset of lines y = slope*x + intercept and answer lower-envelope point queries under updates.

`operations` is a list of tuples. Each tuple is one operation:
- ('add', slope, intercept): add the line y = slope*x + intercept to the multiset.
- ('remove', slope, intercept): remove exactly one line equal to (slope, intercept). The operation is guaranteed to be valid.
- ('query', x): ask for the minimum value of y among all current lines at integer x.

Return a list of integers: the answer to each ('query', x) operation, in the order the queries appear.

Rules:
- slope, intercept, and x are integers with absolute value at most 10^9.
- The multiset may contain duplicate lines.
- If several lines attain the minimum at x, return that minimum value.
- All operations are valid; a query is never made on an empty multiset.

Input size limits:
- len(operations) is at most 100000.
- The number of ('query', x) operations is at most 50000.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
operations = [('add', 1, 0), ('add', -1, 2), ('query', 0), ('query', 1), ('remove', -1, 2), ('query', 1)]
The lines are y = x and y = -x + 2.
- At x = 0: values are 0 and 2, answer 0.
- At x = 1: values are 1 and 1, answer 1.
- After removing y = -x + 2, at x = 1 the only line is y = x, answer 1.
Return [0, 1, 1].
'''

ENTRY = "monotone_queue_lower_envelope_point_query"

def brute(operations):
    lines = []
    out = []
    for op in operations:
        if op[0] == 'add':
            lines.append((op[1], op[2]))
        elif op[0] == 'remove':
            target = (op[1], op[2])
            for i, line in enumerate(lines):
                if line == target:
                    del lines[i]
                    break
        elif op[0] == 'query':
            x = op[1]
            out.append(min(s * x + b for s, b in lines))
    return out

def gen_small(rng):
    ops_list = [
        [],
        [('add', 0, 5)],
        [('add', 2, -3), ('query', 4)],
        [('add', 1, 1), ('add', 1, 2), ('query', 10)],
        [('add', -2, 10), ('add', 3, -5), ('query', 2)],
        [('add', 5, 0), ('add', -5, 0), ('query', 0)],
        [('add', 1, 0), ('add', 1, 0), ('query', 7)],
        [('add', 2, 1), ('add', 3, 0), ('remove', 2, 1), ('query', 5)],
        [('add', 0, 100), ('add', 0, 50), ('query', -100)],
        [('add', 10**9, -10**9), ('add', -10**9, 10**9), ('query', 0)],
        [('add', 1, 0), ('add', 2, 0), ('query', -100), ('query', 100)],
        [('add', 4, 4), ('add', -4, 4), ('query', 1), ('query', 2), ('query', 3)],
        [('add', 1, 5), ('add', 1, 5), ('add', 1, 7), ('query', 0)],
        [('add', -1, 0), ('add', 1, 0), ('query', -5), ('query', 5)],
        [('add', 3, -2), ('add', 3, -2), ('remove', 3, -2), ('query', 10)],
        [('add', 0, 0), ('add', 1, -100), ('query', 50)],
        [('add', 2, 10), ('add', -1, 10), ('query', 0), ('query', 10)],
        [('add', 1, 100), ('add', 1, 0), ('remove', 1, 100), ('query', 100)],
        [('add', 5, 1), ('add', -5, 1), ('add', 0, 100), ('query', 2)],
        [('add', 7, -3), ('add', -7, -3), ('query', 3)],
        [('add', 1, 0), ('add', 1, 0), ('add', 1, 0), ('remove', 1, 0), ('query', 9)],
        [('add', -2, 3), ('add', 2, 3), ('query', -2), ('query', 2)],
        [('add', 100, 0), ('add', -100, 0), ('query', 0)],
        [('add', 1, 2), ('add', 2, 1), ('query', 1), ('query', 2), ('query', 3)],
        [('add', 0, 7), ('add', 0, 8), ('add', 0, 6), ('query', 123)],
        [('add', 6, -6), ('add', -6, 6), ('query', 1)],
        [('add', 9, 0), ('add', 8, 0), ('query', -10)],
        [('add', 4, 0), ('add', 4, 1), ('query', 0)],
        [('add', -3, 9), ('add', 3, 9), ('query', 3)],
    ]
    for _ in range(5):
        ops = []
        active = collections.Counter()
        for _ in range(rng.randint(1, 12)):
            r = rng.random()
            if r < 0.55 or not active:
                s = rng.randint(-5, 5)
                b = rng.randint(-5, 5)
                ops.append(('add', s, b))
                active[(s, b)] += 1
            elif r < 0.8:
                items = list(active.keys())
                s, b = items[rng.randrange(len(items))]
                ops.append(('remove', s, b))
                active[(s, b)] -= 1
                if active[(s, b)] == 0:
                    del active[(s, b)]
            else:
                ops.append(('query', rng.randint(-20, 20)))
        ops_list.append(ops)
    return [(ops,) for ops in ops_list]

def gen_large(rng):
    results = []
    for _ in range(3):
        ops = []
        active = collections.Counter()
        for _ in range(100000):
            r = rng.random()
            if r < 0.45 or not active:
                s = rng.randint(-10**9, 10**9)
                b = rng.randint(-10**9, 10**9)
                ops.append(('add', s, b))
                active[(s, b)] += 1
            elif r < 0.70:
                items = list(active.keys())
                s, b = items[rng.randrange(len(items))]
                ops.append(('remove', s, b))
                active[(s, b)] -= 1
                if active[(s, b)] == 0:
                    del active[(s, b)]
            else:
                ops.append(('query', rng.randint(-10**9, 10**9)))
        results.append((ops,))
    return results
