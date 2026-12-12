SPEC = '''
xor_rank_select_dynamic_set(operations, mask)

Maintain a dynamic ordered set of 20-bit nonnegative integers under the order induced by XOR with a fixed 20-bit mask.

All values and mask are integers in [0, 1048575]. operations is a list of operation tuples:
- ('insert', x): insert x into the set; inserting an existing value is a no-op.
- ('delete', x): delete x from the set; deleting an absent value is a no-op.
- ('rank', x): return the number of elements y in the set such that (y XOR mask) < (x XOR mask). x need not be in the set.
- ('select', k): return the element y in the set whose key (y XOR mask) is the k-th smallest key, with k 0-based. k is always valid.

Return a list containing the results of the 'rank' and 'select' operations, in the order they appear. insert and delete produce no output.

Limits: operations length at most 70000; set size at most 70000; all values and mask are 20-bit. A correct solution must finish the largest inputs in about one second.

Worked example:
operations = [('insert', 1), ('insert', 2), ('insert', 3), ('rank', 2), ('select', 0), ('delete', 2), ('select', 1)]
mask = 1
Keys are: 1^1=0, 2^1=3, 3^1=2.
rank(2): keys smaller than 3 are 0 and 2, so return 2.
select(0): smallest key 0 belongs to element 1, so return 1.
After deleting 2, elements are {1, 3} with keys {0, 2}.
select(1): second-smallest key 2 belongs to element 3, so return 3.
Return [2, 1, 3].
'''

ENTRY = "xor_rank_select_dynamic_set"


def brute(operations, mask):
    s = set()
    out = []
    for op in operations:
        kind = op[0]
        if kind == 'insert':
            s.add(op[1])
        elif kind == 'delete':
            s.discard(op[1])
        elif kind == 'rank':
            x = op[1]
            kx = x ^ mask
            out.append(sum(1 for y in s if ((y ^ mask) < kx)))
        elif kind == 'select':
            k = op[1]
            keys = sorted((y ^ mask, y) for y in s)
            out.append(keys[k][1])
    return out


def gen_small(rng):
    tuples = [
        ([], 0),
        ([('insert', 0)], 0),
        ([('insert', 7), ('rank', 7), ('select', 0)], 0),
        ([('insert', 0), ('insert', 7), ('rank', 7), ('select', 1)], 0),
        ([('insert', 0), ('insert', 7), ('rank', 0), ('select', 0)], 0),
        ([('insert', 3), ('insert', 3), ('select', 0), ('rank', 3)], 0),
        ([('delete', 5)], 3),
        ([('insert', 5), ('delete', 5), ('rank', 5)], 5),
        ([('insert', 5), ('delete', 5), ('insert', 6), ('select', 0)], 5),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('rank', 2), ('select', 0), ('delete', 2), ('select', 1)], 1),
        ([('insert', 0), ('insert', 7), ('rank', 3), ('select', 1)], 7),
        ([('insert', 4), ('insert', 5), ('rank', 4), ('select', 0)], 5),
    ]
    while len(tuples) < 30:
        mask = rng.randrange(8)
        s = set()
        ops = []
        for _ in range(rng.randrange(0, 13)):
            r = rng.random()
            if r < 0.40:
                x = rng.randrange(8)
                s.add(x)
                ops.append(('insert', x))
            elif r < 0.60:
                if s:
                    x = rng.choice(tuple(s))
                    s.discard(x)
                    ops.append(('delete', x))
                else:
                    ops.append(('delete', rng.randrange(8)))
            elif r < 0.80:
                ops.append(('rank', rng.randrange(8)))
            else:
                if s:
                    ops.append(('select', rng.randrange(len(s))))
                else:
                    ops.append(('rank', rng.randrange(8)))
        tuples.append((ops, mask))
    return tuples[:30]


def gen_large(rng):
    tuples = []
    for _ in range(3):
        mask = rng.randrange(1 << 20)
        s = set()
        ops = []
        for _ in range(70000):
            r = rng.random()
            if r < 0.35:
                x = rng.randrange(1 << 20)
                s.add(x)
                ops.append(('insert', x))
            elif r < 0.55:
                if s:
                    x = rng.choice(tuple(s))
                    s.discard(x)
                    ops.append(('delete', x))
                else:
                    ops.append(('delete', rng.randrange(1 << 20)))
            elif r < 0.80:
                ops.append(('rank', rng.randrange(1 << 20)))
            else:
                if s:
                    ops.append(('select', rng.randrange(len(s))))
                else:
                    ops.append(('rank', rng.randrange(1 << 20)))
        tuples.append((ops, mask))
    return tuples
