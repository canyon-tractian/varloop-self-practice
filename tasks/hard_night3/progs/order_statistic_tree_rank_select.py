SPEC = '''order_statistic_tree_rank_select(operations)

Maintain a multiset under insert and delete operations and answer rank of a value and the kth-smallest value.

`operations` is a list of tuples. Each tuple is exactly one of:
- ('insert', x): insert integer x into the multiset.
- ('delete', x): remove one occurrence of integer x if present; otherwise do nothing.
- ('rank', x): ask for the number of elements in the current multiset strictly less than integer x.
- ('select', k): ask for the kth-smallest value, 1-based. If k is not between 1 and the current multiset size, return None.

Return a list containing the answers to all 'rank' and 'select' operations, in the order they appear. 'insert' and 'delete' operations produce no output.

Limits: 0 <= len(operations) <= 200000. Integer values are between -10^9 and 10^9. k is an integer between 1 and 200000, but may be larger than the current multiset size. The solution must handle the largest inputs in about a second.

Worked example:
operations = [('insert', 5), ('insert', 3), ('insert', 5), ('rank', 5), ('select', 2), ('delete', 5), ('select', 2)]
returns [1, 5, 5]
because after inserts the multiset is {3, 5, 5}; rank(5) = 1; select(2) = 5; deleting one 5 leaves {3, 5}; select(2) = 5.'''

ENTRY = "order_statistic_tree_rank_select"

def brute(operations):
    data = []
    out = []
    for op in operations:
        kind = op[0]
        if kind == 'insert':
            data.append(op[1])
        elif kind == 'delete':
            x = op[1]
            if x in data:
                data.remove(x)
        elif kind == 'rank':
            x = op[1]
            out.append(sum(1 for v in data if v < x))
        elif kind == 'select':
            k = op[1]
            if 1 <= k <= len(data):
                out.append(sorted(data)[k - 1])
            else:
                out.append(None)
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    ops_list = [
        [],
        [('insert', 7)],
        [('insert', 7), ('rank', 7), ('select', 1)],
        [('insert', 3), ('insert', 3), ('insert', 3), ('rank', 3), ('select', 1), ('select', 2), ('select', 3)],
        [('insert', 10), ('delete', 4), ('rank', 10)],
        [('insert', 2), ('insert', 2), ('delete', 2), ('select', 1), ('select', 2)],
        [('insert', 9), ('select', 2)],
        [('insert', 1), ('rank', -100), ('rank', 100)],
        [('insert', -10**9), ('insert', 10**9), ('rank', 0), ('select', 1), ('select', 2)],
        [('insert', -5), ('insert', -1), ('insert', -5), ('rank', -1), ('select', 2)],
        [('insert', 4), ('insert', 1), ('insert', 4), ('insert', 2), ('select', 1), ('select', 4)],
        [('insert', 8), ('insert', 8), ('insert', 8), ('delete', 8), ('delete', 8), ('delete', 8), ('rank', 8), ('select', 1)],
        [('insert', 6), ('insert', 1), ('insert', 9), ('insert', 3), ('rank', 5), ('select', 2)],
        [('insert', 5), ('delete', 5), ('rank', 5), ('select', 1)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('delete', 2), ('select', 2)],
        [('insert', 5), ('insert', 5), ('delete', 5), ('delete', 5), ('rank', 5)],
        [('insert', 10), ('insert', 20), ('rank', 15), ('select', 1), ('select', 2)],
        [('insert', 0), ('rank', 0), ('select', 1)],
        [('insert', -3), ('insert', 3), ('rank', 0), ('select', 1), ('select', 2)],
        [('insert', 2), ('insert', 2), ('insert', 2), ('insert', 2), ('rank', 2), ('select', 4)],
        [('insert', 7), ('rank', 6), ('rank', 7), ('rank', 8)],
        [('insert', 1), ('insert', 1), ('insert', 2), ('insert', 2), ('rank', 2), ('select', 3)],
        [('insert', 100), ('insert', 1), ('insert', 50), ('select', 2), ('rank', 50)],
        [('insert', 5), ('insert', 5), ('insert', 5), ('delete', 5), ('rank', 5), ('select', 2)],
        [('insert', -10**9), ('insert', -10**9), ('rank', -10**9), ('select', 2)],
        [('insert', 10**9), ('insert', 10**9), ('rank', 10**9), ('select', 2)],
        [('insert', 4), ('insert', 4), ('insert', 4), ('insert', 4), ('rank', 4), ('select', 4)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('insert', 4), ('insert', 5), ('rank', 3), ('select', 3)],
    ]
    return [(ops,) for ops in ops_list]

def gen_large(rng):
    out = []
    for _ in range(3):
        ops = []
        for _ in range(200000):
            r = rng.random()
            if r < 0.45:
                ops.append(('insert', rng.randint(-1000, 1000)))
            elif r < 0.65:
                ops.append(('delete', rng.randint(-1000, 1000)))
            elif r < 0.85:
                ops.append(('rank', rng.randint(-1000, 1000)))
            else:
                ops.append(('select', rng.randint(1, 200000)))
        out.append((ops,))
    return out
