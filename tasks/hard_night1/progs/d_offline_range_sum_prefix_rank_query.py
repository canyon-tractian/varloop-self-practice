import random

SPEC = '''
d_offline_range_sum_prefix_rank_query: Given a time-ordered sequence of point insertions and offline range-count queries, answer every query.

Function signature:
d_offline_range_sum_prefix_rank_query(ops)

`ops` is a list of operations. Each operation is a list or tuple:
- ['I', x, y]: insert point (x, y) into the active set.
- ['Q', x1, y1, x2, y2]: query the active set. Valid inputs satisfy x1 <= x2 and y1 <= y2.

For each query, return a tuple `(count, rank)`:
- `count` is the number of currently active points `(px, py)` such that `x1 <= px <= x2` and `y1 <= py <= y2`.
- `rank` is the number of currently active points `(px, py)` such that `px <= x2`.

The function returns a list of these tuples, one per query operation, in the order the queries appear. Insert operations produce no output. Duplicate points are allowed and are counted with multiplicity.

Input size limits:
- 1 <= len(ops) <= 200000.
- x, y, x1, x2, y1, y2 are integers in [-1000000000, 1000000000].
- At least one operation is present; queries may be absent.
- A correct solution must handle the largest inputs in about a second.

Worked example:
ops = [
    ['I', 2, 3],
    ['I', 5, 1],
    ['Q', 1, 1, 4, 5],
    ['I', 3, 4],
    ['Q', 1, 1, 4, 5],
]
returns [(1, 1), (2, 2)].
'''

ENTRY = "d_offline_range_sum_prefix_rank_query"

def brute(ops):
    active = []
    answers = []
    for op in ops:
        if op[0] == 'I':
            active.append((op[1], op[2]))
        elif op[0] == 'Q':
            _, x1, y1, x2, y2 = op
            count = 0
            rank = 0
            for px, py in active:
                if px <= x2:
                    rank += 1
                if x1 <= px <= x2 and y1 <= py <= y2:
                    count += 1
            answers.append((count, rank))
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        ([],),
        ([['I', 0, 0]],),
        ([['I', 5, 5], ['Q', 5, 5, 5, 5]],),
        ([['I', 5, 5], ['Q', 6, 6, 10, 10]],),
        ([['I', 1, 1], ['I', 1, 1], ['Q', 1, 1, 1, 1]],),
        ([['I', 1, 9], ['I', 1, 1], ['Q', 1, 1, 1, 5]],),
        ([['I', -1000000000, 1000000000], ['Q', -1000000000, 1000000000, -1000000000, 1000000000]],),
        ([['Q', 0, 0, 10, 10], ['I', 5, 5], ['Q', 0, 0, 10, 10]],),
        ([['I', 5, 10], ['Q', 0, 0, 10, 5]],),
        ([['I', 10, 5], ['Q', 0, 0, 5, 10]],),
        ([['I', 1, 2], ['I', 3, 4]],),
        ([['I', 5, 20], ['Q', 0, 0, 10, 10]],),
        ([['I', 10, 10], ['Q', 0, 0, 10, 10]],),
        ([['I', 5, 5], ['Q', 5, 5, 10, 10]],),
        ([['I', 5, 5], ['Q', 0, 5, 10, 10]],),
        ([['I', 5, 10], ['Q', 0, 0, 10, 10]],),
        ([['I', 5, 5], ['Q', 5, 0, 5, 10]],),
        ([['I', 5, 5], ['I', 5, 5], ['Q', 5, 5, 5, 5]],),
    ]
    for _ in range(20):
        n = rng.randint(0, 12)
        ops = []
        for _i in range(n):
            if rng.random() < 0.55:
                ops.append(['I', rng.randint(-3, 3), rng.randint(-3, 3)])
            else:
                a = rng.randint(-3, 3)
                b = rng.randint(-3, 3)
                c = rng.randint(-3, 3)
                d = rng.randint(-3, 3)
                x1, x2 = (a, b) if a <= b else (b, a)
                y1, y2 = (c, d) if c <= d else (d, c)
                ops.append(['Q', x1, y1, x2, y2])
        cases.append((ops,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for i in range(200000):
            if i % 3 == 2:
                a = rng.randint(-1000, 1000)
                b = rng.randint(-1000, 1000)
                c = rng.randint(-1000, 1000)
                d = rng.randint(-1000, 1000)
                x1, x2 = (a, b) if a <= b else (b, a)
                y1, y2 = (c, d) if c <= d else (d, c)
                ops.append(['Q', x1, y1, x2, y2])
            else:
                ops.append(['I', rng.randint(-1000, 1000), rng.randint(-1000, 1000)])
        cases.append((ops,))
    return cases
