import random

SPEC = '''
weighted_union_xor_cover_depth_cap(n, ops, queries, cap)

You are given n positions 0..n-1. The initial state has no active intervals.

ops is a list of tuples (kind, l, r, w, d):
  - kind == 'add': add interval [l, r] with weight w and depth d to the active multiset.
  - kind == 'del': remove one active interval with exactly the same (l, r, w, d). If none exists, do nothing.

queries is a list of tuples (qkind, l, r):
  - qkind == 'xor': return the XOR of xor_i over all positions i in [l, r] that are stable.
  - qkind == 'count': return the number of positions i in [l, r] that are stable.

For each position i:
  depth_i = number of active intervals whose interval contains i.
  xor_i = XOR of the weights of active intervals whose interval contains i.
  i is stable iff depth_i <= cap.

Return a list of integers, one per query, in the same order as queries.

Rules:
  - 1 <= n <= 150000.
  - 0 <= len(ops) <= 150000, 0 <= len(queries) <= 150000.
  - 0 <= l <= r < n.
  - 0 <= w < 2**20.
  - 0 <= d <= 1000000.
  - 0 <= cap <= 3.
  - All arguments and return values are plain Python literals.
  - The solution must handle the largest sizes in about a second.

Worked example:
  n = 3
  ops = [('add', 0, 2, 5, 1), ('add', 1, 2, 3, 1)]
  queries = [('xor', 0, 2), ('count', 0, 2)]
  cap = 1
  Active intervals: [0,2] weight 5 and [1,2] weight 3.
  depth_0 = 1, xor_0 = 5, stable.
  depth_1 = 2, xor_1 = 5 ^ 3 = 6, not stable.
  depth_2 = 2, xor_2 = 5 ^ 3 = 6, not stable.
  Return [5, 1].
'''

ENTRY = "weighted_union_xor_cover_depth_cap"


def brute(n, ops, queries, cap):
    active = []
    for op in ops:
        kind, l, r, w, d = op
        if kind == 'add':
            active.append((l, r, w, d))
        elif kind == 'del':
            for i, item in enumerate(active):
                if item == (l, r, w, d):
                    del active[i]
                    break
    answers = []
    for q in queries:
        qkind, l, r = q
        if qkind == 'xor':
            acc = 0
            for i in range(l, r + 1):
                depth = 0
                x = 0
                for (il, ir, w, d) in active:
                    if il <= i <= ir:
                        depth += 1
                        x ^= w
                if depth <= cap:
                    acc ^= x
            answers.append(acc)
        elif qkind == 'count':
            cnt = 0
            for i in range(l, r + 1):
                depth = 0
                for (il, ir, w, d) in active:
                    if il <= i <= ir:
                        depth += 1
                if depth <= cap:
                    cnt += 1
            answers.append(cnt)
        else:
            raise ValueError('unknown query kind')
    return answers


def gen_small(rng):
    cases = [
        (1, [], [('xor', 0, 0), ('count', 0, 0)], 0),
        (1, [('add', 0, 0, 7, 3)], [('xor', 0, 0), ('count', 0, 0)], 0),
        (1, [('add', 0, 0, 7, 3)], [('xor', 0, 0), ('count', 0, 0)], 1),
        (2, [('add', 0, 1, 1, 1)], [('xor', 0, 1), ('count', 0, 1)], 1),
        (2, [('add', 0, 1, 1, 1), ('add', 0, 1, 1, 1)], [('xor', 0, 1), ('count', 0, 1)], 1),
        (2, [('add', 0, 1, 1, 1), ('add', 0, 1, 1, 1)], [('xor', 0, 1), ('count', 0, 1)], 2),
        (3, [('add', 0, 2, 5, 1), ('add', 1, 2, 3, 1)], [('xor', 0, 2), ('count', 0, 2)], 1),
        (3, [('add', 0, 2, 5, 1), ('del', 0, 2, 5, 1)], [('xor', 0, 2), ('count', 0, 2)], 0),
        (3, [('add', 0, 2, 0, 9)], [('xor', 0, 2), ('count', 0, 2)], 0),
        (4, [('add', 0, 3, 2, 1), ('add', 1, 2, 2, 1)], [('xor', 0, 3), ('count', 0, 3)], 1),
        (4, [('add', 0, 3, 2, 1), ('add', 1, 2, 2, 1)], [('xor', 0, 3), ('count', 0, 3)], 2),
        (5, [('add', 0, 4, 9, 1), ('add', 0, 4, 9, 1), ('add', 0, 4, 9, 1)], [('xor', 0, 4), ('count', 0, 4)], 2),
        (5, [('add', 0, 4, 9, 1), ('add', 0, 4, 9, 1), ('add', 0, 4, 9, 1)], [('xor', 0, 4), ('count', 0, 4)], 3),
        (2, [('add', 0, 0, 4, 1), ('add', 1, 1, 4, 1)], [('xor', 0, 1), ('count', 0, 1)], 0),
        (6, [('add', 0, 5, 1, 1), ('add', 2, 3, 2, 1), ('del', 2, 3, 2, 1)], [('xor', 0, 5), ('count', 0, 5)], 1),
        (6, [('add', 0, 5, 1, 1), ('add', 2, 3, 2, 1), ('del', 2, 3, 2, 1)], [('xor', 0, 5), ('count', 0, 5)], 0),
        (3, [('add', 0, 1, 8, 1), ('add', 1, 2, 8, 1)], [('xor', 0, 2), ('count', 0, 2)], 1),
        (3, [('add', 0, 1, 8, 1), ('add', 1, 2, 8, 1)], [('xor', 0, 2), ('count', 0, 2)], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        ops = []
        for _ in range(rng.randint(0, 6)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            w = rng.randint(0, 7)
            d = rng.randint(0, 3)
            kind = 'add' if rng.random() < 0.75 else 'del'
            ops.append((kind, l, r, w, d))
        queries = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            qkind = rng.choice(['xor', 'count'])
            queries.append((qkind, l, r))
        cap = rng.randint(0, 2)
        cases.append((n, ops, queries, cap))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        ops = []
        for _ in range(150000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, min(n - 1, l + 5000))
            w = rng.randint(0, 2**20 - 1)
            d = rng.randint(0, 1000000)
            ops.append(('add', l, r, w, d))
        queries = []
        for _ in range(150000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, min(n - 1, l + 5000))
            qkind = rng.choice(['xor', 'count'])
            queries.append((qkind, l, r))
        cap = rng.choice([0, 1, 2, 3])
        cases.append((n, ops, queries, cap))
    return cases
