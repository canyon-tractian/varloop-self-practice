import random

SPEC = '''
incremental_rank_xor_cutoff_stream(ops)

ops is a list of operation tuples. Supported operations are:
- ('insert', x): add one copy of integer x to the multiset.
- ('delete', x): remove one copy of integer x if present; otherwise do nothing.
- ('rank', x): query the number of elements strictly less than x.
- ('select', k): query the k-th smallest element, 1-based; if k is not between 1 and the current size, return None.
- ('xor_below', t): query the XOR of all elements strictly less than t.

Return a list containing the answers to query operations, in the order they appear. insert and delete operations produce no output.

Limits: ops length is at most 20000. Values x and thresholds t are integers in [0, 2**20]. select k is an integer in [1, 20000]. The solution must handle the largest inputs in about one second.

Worked example:
ops = [('insert', 5), ('insert', 3), ('insert', 5), ('rank', 5), ('select', 2), ('xor_below', 5), ('delete', 5), ('select', 2), ('xor_below', 6)]
returns [1, 5, 3, 5, 6]
'''

ENTRY = "incremental_rank_xor_cutoff_stream"


def brute(ops):
    items = []
    out = []
    for op in ops:
        kind = op[0]
        if kind == 'insert':
            items.append(op[1])
        elif kind == 'delete':
            x = op[1]
            try:
                items.remove(x)
            except ValueError:
                pass
        elif kind == 'rank':
            x = op[1]
            out.append(sum(1 for v in items if v < x))
        elif kind == 'select':
            k = op[1]
            if 1 <= k <= len(items):
                out.append(sorted(items)[k - 1])
            else:
                out.append(None)
        elif kind == 'xor_below':
            t = op[1]
            acc = 0
            for v in items:
                if v < t:
                    acc ^= v
            out.append(acc)
        else:
            raise ValueError(f"unknown op: {kind}")
    return out


def gen_small(rng):
    cases = [
        ([],),
        ([('insert', 0)],),
        ([('insert', 0), ('rank', 0)],),
        ([('insert', 0), ('rank', 1)],),
        ([('insert', 7), ('select', 1)],),
        ([('insert', 7), ('select', 2)],),
        ([('insert', 7), ('xor_below', 7)],),
        ([('insert', 7), ('xor_below', 8)],),
        ([('insert', 5), ('delete', 5), ('select', 1)],),
        ([('delete', 9)],),
        ([('insert', 4), ('insert', 4), ('insert', 4), ('rank', 4), ('select', 2)],),
        ([('insert', 0), ('insert', 2**20 - 1), ('xor_below', 2**20)],),
        ([('insert', 3), ('insert', 5), ('delete', 3), ('xor_below', 6)],),
        ([('insert', 2), ('insert', 2), ('delete', 2), ('select', 1), ('select', 2)],),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('rank', 3), ('select', 3)],),
        ([('insert', 8), ('insert', 8), ('delete', 8), ('rank', 9), ('xor_below', 9)],),
    ]
    for _ in range(15):
        ops = []
        for _ in range(rng.randint(0, 18)):
            kind = rng.choice(['insert', 'delete', 'rank', 'select', 'xor_below'])
            if kind == 'insert':
                ops.append(('insert', rng.randint(0, 7)))
            elif kind == 'delete':
                ops.append(('delete', rng.randint(0, 7)))
            elif kind == 'rank':
                ops.append(('rank', rng.randint(0, 8)))
            elif kind == 'select':
                ops.append(('select', rng.randint(1, 6)))
            else:
                ops.append(('xor_below', rng.randint(0, 9)))
        cases.append((ops,))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(20000):
            r = rng.random()
            if r < 0.35:
                ops.append(('insert', rng.randint(0, 2**20 - 1)))
            elif r < 0.55:
                ops.append(('delete', rng.randint(0, 2**20 - 1)))
            elif r < 0.70:
                ops.append(('rank', rng.randint(0, 2**20)))
            elif r < 0.85:
                ops.append(('select', rng.randint(1, 20000)))
            else:
                ops.append(('xor_below', rng.randint(0, 2**20)))
        cases.append((ops,))
    return cases
