SPEC = """online_kth_order_statistics_removal(operations): You are given a list `operations` of operation tuples. Each operation is one of:
- ('insert', x): insert integer x into the current multiset.
- ('delete', x): delete one occurrence of integer x if it is present; otherwise do nothing.
- ('kth', k): query the kth smallest value (1-based) of the current multiset. If k is not an integer in [1, current size], return None.
- ('size',): query the current number of elements.
Return a list containing the results of the query operations ('kth' and 'size'), in the order they appear. Insert and delete operations produce no output.
Input limits: 0 <= len(operations) <= 120000; integer values x are in [-1000000000, 1000000000]; k is an integer. A correct solution must finish all three large test cases in about one second.
Worked example: operations = [('insert', 5), ('insert', 1), ('insert', 5), ('kth', 1), ('delete', 5), ('kth', 2), ('size',)] -> [1, 5, 2]."""

ENTRY = "online_kth_order_statistics_removal"

def brute(operations):
    data = []
    out = []
    for op in operations:
        kind = op[0]
        if kind == 'insert':
            data.append(op[1])
        elif kind == 'delete':
            x = op[1]
            try:
                data.remove(x)
            except ValueError:
                pass
        elif kind == 'kth':
            k = op[1]
            if not isinstance(k, int) or k < 1 or k > len(data):
                out.append(None)
            else:
                out.append(sorted(data)[k - 1])
        elif kind == 'size':
            out.append(len(data))
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    cases = [
        [],
        [('size',)],
        [('insert', 7), ('size',)],
        [('insert', 7), ('kth', 1)],
        [('insert', 7), ('kth', 2)],
        [('insert', 2), ('insert', 1), ('kth', 1), ('kth', 2)],
        [('insert', 5), ('insert', 5), ('insert', 5), ('kth', 1), ('kth', 2), ('kth', 3)],
        [('insert', 3), ('delete', 9), ('size',)],
        [('insert', 5), ('insert', 5), ('delete', 5), ('size',)],
        [('insert', 5), ('delete', 5), ('size',)],
        [('insert', 3), ('kth', 0)],
        [('insert', 3), ('kth', 2)],
        [('insert', -5), ('insert', -1), ('insert', 3), ('kth', 2)],
        [('insert', -1000000000), ('insert', 1000000000), ('kth', 1), ('kth', 2)],
        [('insert', 4), ('insert', 4), ('delete', 4), ('delete', 4), ('size',)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('delete', 2), ('kth', 2), ('size',)],
        [('insert', 10), ('insert', 20), ('insert', 30), ('kth', 3), ('delete', 10), ('kth', 2)],
        [('insert', 8), ('insert', 8), ('insert', 8), ('delete', 8), ('delete', 8), ('kth', 1), ('size',)],
        [('insert', -100), ('insert', -200), ('kth', 1), ('kth', 2)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('insert', 4), ('kth', 2), ('kth', 3)],
        [('insert', 6), ('delete', 6), ('insert', 6), ('kth', 1), ('size',)],
        [('insert', 9), ('insert', 1), ('insert', 9), ('kth', 2), ('delete', 9), ('kth', 2)],
        [('size',), ('insert', 5), ('size',), ('kth', 1)],
        [('insert', 2), ('insert', 2), ('insert', 1), ('kth', 1), ('kth', 2), ('kth', 3)],
        [('insert', 100), ('insert', -100), ('insert', 0), ('kth', 2)],
        [('insert', 1), ('insert', 1), ('insert', 1), ('insert', 1), ('delete', 1), ('kth', 3), ('size',)],
        [('insert', 7), ('insert', 7), ('delete', 7), ('insert', 7), ('kth', 1), ('kth', 2), ('size',)],
        [('insert', -1), ('insert', -1), ('insert', -1), ('delete', -1), ('kth', 2), ('size',)],
    ]
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        counts = {}
        values_pool = []
        size = 0
        for _ in range(120000):
            r = rng.random()
            if size == 0 or r < 0.55:
                x = rng.randint(-1000000000, 1000000000)
                ops.append(('insert', x))
                counts[x] = counts.get(x, 0) + 1
                values_pool.append(x)
                size += 1
            elif r < 0.80:
                deleted = False
                for _ in range(8):
                    x = values_pool[rng.randrange(len(values_pool))]
                    if counts.get(x, 0) > 0:
                        counts[x] -= 1
                        if counts[x] == 0:
                            del counts[x]
                        size -= 1
                        ops.append(('delete', x))
                        deleted = True
                        break
                if not deleted:
                    ops.append(('size',))
            else:
                if size > 0:
                    k = rng.randint(1, size)
                    ops.append(('kth', k))
                else:
                    ops.append(('size',))
        cases.append((ops,))
    return cases
