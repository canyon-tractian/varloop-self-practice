import random

SPEC = '''
dynamic_rank_select_xor_cutoff(q, operations)

q is a nonnegative integer pivot. For any integer x, define key(x) = x xor q.
The set stores distinct integers only.

Operations, in order:
- ('insert', x): add x to the set.
- ('delete', x): remove x if present; otherwise do nothing.
- ('rank', x): append the number of stored elements y whose key(y) is strictly less than key(x).
- ('select', k): append the original integer x whose key(x) is the kth smallest key, where k is 1-based. If k is not between 1 and the current set size, append None.
- ('cutoff', l, r, v, c): append the largest integer z in [l, r] such that (z xor v) <= c, or None if no such z exists.

Return a list of outputs, one per operation, in operation order.

Limits: 1 <= len(operations) <= 40000. q, x, l, r, v, c are integers with 0 <= value < 2**31. l <= r. c >= 0. k >= 0. The solution must handle the largest inputs in about one second.

Worked example:
dynamic_rank_select_xor_cutoff(5, [('insert', 1), ('insert', 6), ('insert', 7), ('rank', 6), ('select', 2), ('cutoff', 0, 10, 0, 3), ('delete', 6), ('select', 2)])
== [1, 6, 3, 1]
'''

ENTRY = "dynamic_rank_select_xor_cutoff"


def brute(q, operations):
    s = set()
    out = []
    for op in operations:
        kind = op[0]
        if kind == 'insert':
            s.add(op[1])
        elif kind == 'delete':
            s.discard(op[1])
        elif kind == 'rank':
            kx = op[1] ^ q
            out.append(sum(1 for y in s if (y ^ q) < kx))
        elif kind == 'select':
            k = op[1]
            keys = sorted(y ^ q for y in s)
            if k < 1 or k > len(keys):
                out.append(None)
            else:
                out.append(keys[k - 1] ^ q)
        elif kind == 'cutoff':
            l, r, v, c = op[1], op[2], op[3], op[4]
            best = None
            for z in range(l, r + 1):
                if (z ^ v) <= c:
                    best = z
            out.append(best)
        else:
            raise ValueError('unknown operation')
    return out


def gen_small(rng):
    return [
        (0, []),
        (0, [('rank', 5)]),
        (0, [('select', 1)]),
        (0, [('insert', 7), ('select', 1)]),
        (0, [('insert', 7), ('select', 2)]),
        (0, [('insert', 7), ('select', 0)]),
        (0, [('insert', 7), ('delete', 7), ('rank', 7)]),
        (0, [('insert', 7), ('delete', 8), ('rank', 7)]),
        (0, [('insert', 3), ('insert', 3), ('select', 1)]),
        (0, [('insert', 1), ('insert', 2), ('insert', 3), ('rank', 2)]),
        (0, [('insert', 1), ('insert', 2), ('insert', 3), ('select', 2)]),
        (5, [('insert', 1), ('insert', 6), ('insert', 7), ('rank', 6)]),
        (5, [('insert', 1), ('insert', 6), ('insert', 7), ('select', 2)]),
        (5, [('insert', 1), ('insert', 6), ('insert', 7), ('cutoff', 0, 10, 0, 3)]),
        (0, [('cutoff', 5, 10, 0, 2)]),
        (0, [('cutoff', 0, 10, 0, 3)]),
        (0, [('cutoff', 0, 10, 0, 100)]),
        (0, [('cutoff', 0, 10, 5, 0)]),
        (0, [('cutoff', 0, 10, 5, 1)]),
        (0, [('cutoff', 0, 10, 5, 2)]),
        (0, [('insert', 0), ('rank', 0), ('select', 1)]),
        (0, [('insert', 2**31 - 1), ('rank', 2**31 - 1), ('select', 1)]),
        (0, [('insert', 1), ('insert', 4), ('insert', 8), ('rank', 4)]),
        (0, [('insert', 1), ('insert', 4), ('insert', 8), ('select', 3)]),
        (0, [('insert', 1), ('insert', 4), ('insert', 8), ('cutoff', 0, 10, 0, 4)]),
        (0, [('insert', 1), ('insert', 4), ('insert', 8), ('delete', 4), ('select', 2)]),
        (0, [('insert', 9), ('insert', 3), ('insert', 6), ('rank', 6)]),
        (0, [('insert', 9), ('insert', 3), ('insert', 6), ('select', 2)]),
        (0, [('insert', 9), ('insert', 3), ('insert', 6), ('cutoff', 0, 9, 0, 5)]),
        (0, [('insert', 9), ('insert', 3), ('insert', 6), ('cutoff', 0, 9, 0, 2)]),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        q = rng.randrange(0, 2**31)
        ops = []
        for _ in range(40000):
            r = rng.random()
            if r < 0.25:
                ops.append(('insert', rng.randrange(0, 2**31)))
            elif r < 0.35:
                ops.append(('delete', rng.randrange(0, 2**31)))
            elif r < 0.55:
                ops.append(('rank', rng.randrange(0, 2**31)))
            elif r < 0.75:
                ops.append(('select', rng.randrange(1, 20001)))
            else:
                l = rng.randrange(0, 1000)
                rr = l + rng.randrange(0, 100)
                v = rng.randrange(0, 2**31)
                c = rng.randrange(0, 2**31)
                ops.append(('cutoff', l, rr, v, c))
        cases.append((q, ops))
    return cases
