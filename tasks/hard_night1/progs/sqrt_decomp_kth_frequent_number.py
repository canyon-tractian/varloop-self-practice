```python
import random

SPEC = '''
sqrt_decomp_kth_frequent_number(operations)

You are given a list of operations on a multiset of integers. Each operation is a tuple:
- ('add', x): increase the frequency of integer x by 1.
- ('remove', x): decrease the frequency of integer x by 1. This is only issued when x currently has positive frequency.
- ('query', k): ask for the kth most frequent integer.

For a query, consider only integers with positive frequency. Sort them by frequency descending, and break ties by integer value ascending. Return the kth integer for 1-based k. If fewer than k distinct integers have positive frequency, return None.

Return a list containing the answer to each query operation, in the order the queries appear. Non-query operations do not produce output.

Limits: 0 <= len(operations) <= 150000; x is an integer from 1 to 100000; k is an integer from 1 to 100000. The solution must handle the largest inputs in about a second.

Worked example:
operations = [('add', 5), ('add', 3), ('add', 5), ('add', 7), ('add', 3), ('add', 5), ('query', 1), ('query', 2), ('query', 3), ('query', 4)]
Frequencies are 5:3, 3:2, 7:1. Sorted by frequency then value: 5, 3, 7.
Return [5, 3, 7, None].
'''

ENTRY = "sqrt_decomp_kth_frequent_number"

def brute(operations):
    counts = {}
    answers = []
    for op in operations:
        kind = op[0]
        if kind == 'add':
            x = op[1]
            counts[x] = counts.get(x, 0) + 1
        elif kind == 'remove':
            x = op[1]
            counts[x] -= 1
            if counts[x] == 0:
                del counts[x]
        elif kind == 'query':
            k = op[1]
            items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
            if 1 <= k <= len(items):
                answers.append(items[k - 1][0])
            else:
                answers.append(None)
        else:
            raise ValueError('unknown operation')
    return answers

def gen_small(rng):
    cases = [
        [],
        [('add', 42)],
        [('add', 42), ('query', 1)],
        [('add', 42), ('query', 2)],
        [('add', 9), ('add', 3), ('query', 1), ('query', 2)],
        [('add', 5), ('add', 1), ('add', 7), ('query', 1), ('query', 2), ('query', 3)],
        [('add', 5), ('add', 3), ('add', 5), ('add', 7), ('add', 3), ('add', 5), ('query', 1), ('query', 2), ('query', 3), ('query', 4)],
        [('add', 5), ('add', 5), ('add', 3), ('remove', 5), ('query', 1), ('query', 2)],
        [('add', 5), ('add', 3), ('remove', 5), ('query', 1), ('query', 2)],
        [('add', 1), ('add', 100000), ('add', 1), ('query', 1), ('query', 2)],
        [('add', 5), ('query', 100000)],
        [('add', 7), ('add', 7), ('add', 7), ('add', 7), ('add', 7), ('query', 1), ('query', 2)],
        [('add', 2), ('add', 2), ('remove', 2), ('add', 4), ('query', 1), ('query', 2)],
        [('add', 8), ('add', 8), ('add', 2), ('add', 2), ('remove', 8), ('query', 1), ('query', 2)],
        [('add', 1), ('add', 2), ('add', 2), ('query', 1), ('query', 1), ('query', 2)],
        [('add', 100000), ('add', 1), ('add', 100000), ('query', 1), ('query', 2)],
        [('add', 3), ('add', 1), ('add', 2), ('query', 1), ('query', 2), ('query', 3)],
        [('add', 5), ('remove', 5), ('query', 1)],
        [('add', 9), ('remove', 9), ('add', 4), ('query', 1)],
        [('add', 6), ('add', 6), ('add', 1), ('add', 1), ('add', 9), ('add', 9), ('query', 1), ('query', 2), ('query', 3)],
        [('add', 4), ('add', 4), ('add', 4), ('add', 1), ('add', 1), ('query', 1), ('query', 2), ('query', 3)],
        [('add', 10), ('add', 20), ('add', 10), ('remove', 10), ('add', 30), ('query', 1), ('query', 2), ('query', 3)],
        [('add', 5)] * 10 + [('query', 1), ('query', 2)],
        [('add', 2)] * 10 + [('add', 3), ('query', 1), ('query', 2)],
        [('add', 1), ('add', 2), ('add', 3), ('add', 2), ('query', 1), ('query', 2), ('query', 3)],
    ]
    for _ in range(5):
        counts = {}
        ops = []
        for _j in range(rng.randint(0, 12)):
            r = rng.random()
            x = rng.randint(1, 5)
            if r < 0.5:
                ops.append(('add', x))
                counts[x] = counts.get(x, 0) + 1
            elif r < 0.8:
                if counts.get(x, 0) > 0:
                    ops.append(('remove', x))
                    counts[x] -= 1
                    if counts[x] == 0:
                        del counts[x]
                else:
                    ops.append(('add', x))
                    counts[x] = 1
            else:
                ops.append(('query', rng.randint(1, 4)))
        cases.append(ops)
    return [(case,) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        counts = {}
        ops = []
        for _i in range(150000):
            r = rng.random()
            x = rng.randint(1, 100000)
            if r < 0.45:
                ops.append(('add', x))
                counts[x] = counts.get(x, 0) + 1
            elif r < 0.75:
                if counts.get(x, 0) > 0:
                    ops.append(('remove', x))
                    counts[x] -= 1
                    if counts[x] == 0:
                        del counts[x]
                else:
                    ops.append(('add', x))
                    counts[x] = 1
            else:
