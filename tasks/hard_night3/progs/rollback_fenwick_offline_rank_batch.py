SPEC = '''
rollback_fenwick_offline_rank_batch(operations)

operations is a list of tuples. Each tuple is one of:
  ('insert', x): insert integer x into the current set; inserting an already-present x changes nothing.
  ('delete', x): delete integer x from the current set; deleting an absent x changes nothing.
  ('count', x): query the number of currently inserted points with coordinate <= x.
  ('rank', x): query the number of currently inserted points with coordinate < x.

Return a list of integers containing the answers to the 'count' and 'rank' queries, in the order they appear.

Limits: 1 <= len(operations) <= 200000. Coordinates are integers in [-1000000000, 1000000000]. The solution must handle the largest inputs in about a second.

Example:
operations = [('insert', 5), ('insert', 1), ('count', 5), ('rank', 5), ('delete', 1), ('count', 10)]
returns [2, 1, 1]
'''

ENTRY = "rollback_fenwick_offline_rank_batch"

def brute(operations):
    s = set()
    out = []
    for op in operations:
        kind = op[0]
        x = op[1]
        if kind == 'insert':
            s.add(x)
        elif kind == 'delete':
            s.discard(x)
        elif kind == 'count':
            out.append(sum(1 for y in s if y <= x))
        elif kind == 'rank':
            out.append(sum(1 for y in s if y < x))
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    cases = [
        [],
        [('count', 0)],
        [('insert', 0), ('count', 0)],
        [('insert', 10**9), ('count', 10**9)],
        [('insert', -10**9), ('count', -10**9)],
        [('insert', 5), ('insert', 5), ('count', 5)],
        [('insert', 5), ('delete', 5), ('count', 5)],
        [('delete', 7), ('count', 100)],
        [('insert', 3), ('insert', 1), ('insert', 2), ('count', 2), ('rank', 2)],
        [('insert', 4), ('insert', 4), ('rank', 4)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('count', 2), ('rank', 3)],
        [('insert', 10), ('delete', 10), ('insert', 10), ('count', 10)],
        [('insert', -5), ('insert', 5), ('count', 0)],
        [('insert', -5), ('insert', 5), ('rank', 0)],
        [('insert', 0), ('count', -1), ('rank', 0)],
        [('insert', 0), ('count', 0), ('rank', 0)],
        [('insert', 2), ('insert', 1), ('delete', 1), ('count', 2), ('rank', 2)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('delete', 2), ('count', 3), ('rank', 3)],
        [('insert', 100), ('insert', 200), ('insert', 300), ('count', 250), ('rank', 200)],
        [('insert', 50), ('insert', 50), ('delete', 50), ('count', 50)],
        [('insert', 7), ('count', 6), ('count', 7), ('rank', 7)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('insert', 4), ('count', 3), ('rank', 4)],
        [('insert', -100), ('insert', 100), ('count', 0), ('rank', 0), ('count', 100)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('insert', 4), ('insert', 5), ('delete', 3), ('count', 5), ('rank', 3)],
    ]
    ops = []
    for _ in range(20):
        x = rng.randint(-10, 10)
        r = rng.random()
        if r < 0.35:
            ops.append(('insert', x))
        elif r < 0.55:
            ops.append(('delete', x))
        elif r < 0.8:
            ops.append(('count', x))
        else:
            ops.append(('rank', x))
    cases.append(ops)
    return [(case,) for case in cases]

def gen_large(rng):
    out = []
    for _ in range(3):
        ops = []
        for _ in range(200000):
            x = rng.randint(-10**9, 10**9)
            r = rng.random()
            if r < 0.35:
                ops.append(('insert', x))
            elif r < 0.55:
                ops.append(('delete', x))
            elif r < 0.8:
                ops.append(('count', x))
            else:
                ops.append(('rank', x))
        out.append((ops,))
    return out
