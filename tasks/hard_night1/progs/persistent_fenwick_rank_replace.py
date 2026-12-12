SPEC = '''
persistent_fenwick_rank_replace(values, floors, ceils, queries)

You are given N items. Item i has current value values[i], lower bound floors[i], and upper bound ceils[i]. Item i is active exactly when floors[i] <= values[i] <= ceils[i]. Updates may make floors[i] > ceils[i]; then item i is inactive.

Queries are operations applied in order:
- ('set', i, x): set values[i] = x.
- ('lo', i, x): set floors[i] = x.
- ('hi', i, x): set ceils[i] = x.
- ('rank', i): ask for the rank of item i among active items.

For a 'rank' query, sort active items by (value, index), with indices 0-based. The rank is the 1-based position of item i in that sorted list. If item i is inactive, the answer is 0. Return a list containing one integer for each 'rank' query, in the order they appear.

Limits: 0 <= N <= 8000, 0 <= len(queries) <= 8000, all values and bounds are integers from -1000000000 to 1000000000, and indices are valid. The solution must handle the largest inputs in about a second.

Worked example:
values = [5, 5, 9]
floors = [0, 0, 10]
ceils = [10, 10, 20]
queries = [('rank', 0), ('rank', 1), ('rank', 2), ('lo', 2, 0), ('rank', 2)]
returns [1, 2, 0, 3]
'''

ENTRY = "persistent_fenwick_rank_replace"

def brute(values, floors, ceils, queries):
    v = list(values)
    lo = list(floors)
    hi = list(ceils)
    out = []
    for op in queries:
        kind = op[0]
        if kind == 'set':
            _, i, x = op
            v[i] = x
        elif kind == 'lo':
            _, i, x = op
            lo[i] = x
        elif kind == 'hi':
            _, i, x = op
            hi[i] = x
        elif kind == 'rank':
            _, i = op
            active = [j for j in range(len(v)) if lo[j] <= v[j] <= hi[j]]
            active.sort(key=lambda j: (v[j], j))
            if not (lo[i] <= v[i] <= hi[i]):
                out.append(0)
            else:
                rank = 0
                for j in active:
                    rank += 1
                    if j == i:
                        break
                out.append(rank)
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    cases = []
    cases.append(([], [], [], []))
    cases.append(([5], [10], [20], [('rank', 0)]))
    cases.append(([5], [0], [10], [('rank', 0)]))
    cases.append(([5], [0], [10], [('set', 0, 20), ('rank', 0)]))
    cases.append(([5, 5, 5], [0, 0, 0], [10, 10, 10], [('rank', 0), ('rank', 1), ('rank', 2)]))
    cases.append(([5, 5, 5], [0, 0, 6], [10, 10, 7], [('rank', 0), ('rank', 1), ('rank', 2)]))
    cases.append(([-1000000000, 1000000000], [-1000000000, -1000000000], [1000000000, 1000000000], [('rank', 0), ('rank', 1)]))
    cases.append(([5], [10], [0], [('rank', 0)]))
    cases.append(([5], [10], [20], [('lo', 0, 0), ('rank', 0)]))
    cases.append(([5], [0], [4], [('hi', 0, 10), ('rank', 0)]))
    cases.append(([5, 1, 9], [0, 0, 0], [10, 10, 10], [('set', 2, 1), ('rank', 0), ('rank', 1), ('rank', 2)]))
    cases.append(([3, 3, 3, 3], [0, 0, 0, 0], [10, 10, 10, 10], [('lo', 1, 4), ('rank', 0), ('rank', 1), ('rank', 2), ('rank', 3)]))
    cases.append(([7], [7], [7], [('rank', 0)]))
    cases.append(([7], [8], [9], [('set', 0, 8), ('rank', 0)]))
    while len(cases) < 28:
        n = rng.randint(0, 4)
        values = [rng.randint(-3, 3) for _ in range(n)]
        floors = [rng.randint(-4, 4) for _ in range(n)]
        ceils = [rng.randint(-4, 4) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 8)):
                op = rng.choice(['set', 'lo', 'hi', 'rank'])
                i = rng.randrange(n)
                if op == 'rank':
                    queries.append(('rank', i))
                else:
                    queries.append((op, i, rng.randint(-4, 4)))
        cases.append((values, floors, ceils, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 8000
        values = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        floors = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        ceils = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        queries = []
        for _ in range(8000):
            op = rng.choice(['set', 'lo', 'hi', 'rank'])
            i = rng.randrange(n)
            if op == 'rank':
                queries.append(('rank', i))
            else:
                queries.append((op, i, rng.randint(-1000000000, 1000000000)))
        cases.append((values, floors, ceils, queries))
    return cases
