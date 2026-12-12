SPEC = '''
online_rank_selection_xor_budget(ops, budget)

ops is a list of operations. Each operation is a tuple:
- ('insert', x): insert integer x into a multiset. x is in [0, 63].
- ('select', k, y): return the value of the kth smallest inserted item whose value v satisfies (v XOR y) <= budget. k is a positive integer. If k < 1 or fewer than k items satisfy the XOR condition, return -1.
- ('rank_of', seq, y): return the 1-based stable rank of the inserted item with insertion index seq among items whose value satisfies (v XOR y) <= budget. If seq is invalid, or that item's value does not satisfy the XOR condition, return -1.

Stable order is by (value, insertion index), where insertion index is 0-based in the order items were inserted. For select, return only the value of the kth item in that stable order. For rank_of, return its position in that stable order.

Return a list of integers, one result per select/rank_of operation, in the order those operations appear. Insert operations produce no output.

Limits: len(ops) <= 50000; inserts <= 35000; queries <= 15000; x, y, budget are in [0, 63]. The solution must handle the largest sizes in about one second.

Example:
online_rank_selection_xor_budget([('insert', 5), ('insert', 3), ('insert', 5), ('select', 1, 1), ('select', 2, 1), ('rank_of', 1, 1), ('rank_of', 0, 1)], 2)
== [3, -1, 1, -1]
'''

ENTRY = "online_rank_selection_xor_budget"

def brute(ops, budget):
    items = []
    out = []
    for op in ops:
        kind = op[0]
        if kind == 'insert':
            items.append((op[1], len(items)))
        elif kind == 'select':
            k, y = op[1], op[2]
            allowed = [(v, s) for v, s in items if ((v ^ y) <= budget)]
            allowed.sort(key=lambda item: (item[0], item[1]))
            if k < 1 or k > len(allowed):
                out.append(-1)
            else:
                out.append(allowed[k - 1][0])
        elif kind == 'rank_of':
            seq, y = op[1], op[2]
            if seq < 0 or seq >= len(items):
                out.append(-1)
                continue
            v, s = items[seq]
            if (v ^ y) > budget:
                out.append(-1)
                continue
            allowed = [(val, sq) for val, sq in items if ((val ^ y) <= budget)]
            allowed.sort(key=lambda item: (item[0], item[1]))
            pos = -1
            for idx, (val, sq) in enumerate(allowed, start=1):
                if sq == seq:
                    pos = idx
                    break
            out.append(pos)
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    cases = [
        ([], 0),
        ([('insert', 0)], 0),
        ([('insert', 63)], 63),
        ([('insert', 5), ('insert', 5), ('insert', 3)], 0),
        ([('insert', 5), ('insert', 5), ('insert', 3), ('select', 1, 0), ('select', 2, 0), ('select', 3, 0)], 0),
        ([('insert', 7), ('insert', 7), ('rank_of', 0, 7), ('rank_of', 1, 7)], 0),
        ([('insert', 0), ('insert', 63), ('select', 1, 63), ('select', 2, 63)], 0),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('select', 2, 2)], 1),
        ([('insert', 9), ('select', 1, 9)], 0),
        ([('insert', 10), ('insert', 11), ('rank_of', 0, 3)], 2),
        ([('insert', 5), ('insert', 5), ('rank_of', 1, 5)], 0),
        ([('insert', 6), ('select', 0, 6), ('select', 1, 6)], 63),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        ops = []
        for i in range(n):
            if not ops or rng.random() < 0.65:
                ops.append(('insert', rng.randint(0, 7)))
            elif rng.random() < 0.5:
                ops.append(('select', rng.randint(1, n + 2), rng.randint(0, 7)))
            else:
                ops.append(('rank_of', rng.randint(-1, n + 1), rng.randint(0, 7)))
        cases.append((ops, rng.randint(0, 7)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        inserts = 35000
        queries = 15000
        for _ in range(inserts):
            ops.append(('insert', rng.randint(0, 63)))
        for _ in range(queries):
            if rng.random() < 0.5:
                ops.append(('select', rng.randint(1, inserts + 2), rng.randint(0, 63)))
            else:
                ops.append(('rank_of', rng.randint(-1, inserts + 1), rng.randint(0, 63)))
        cases.append((ops, rng.randint(0, 63)))
    return cases
