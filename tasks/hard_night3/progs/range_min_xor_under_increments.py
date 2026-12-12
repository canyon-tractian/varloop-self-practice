SPEC = '''
range_min_xor_under_increments(n, a, queries)

Maintain an array a of n integer xor labels. Process queries in order and return a list of answers for every ('min', l, r) query, in query order.

Arguments:
- n: integer length of a.
- a: list of n integers, the initial labels.
- queries: list of query tuples. Each query is one of:
  - ('inc', i, delta): add delta to a[i].
  - ('dec', l, r, delta): subtract delta from every a[j] with l <= j <= r.
  - ('min', l, r): append min(a[j] for j in [l, r]) to the answer list.

Rules:
- 0 <= n <= 100000.
- 0 <= len(queries) <= 100000.
- delta is an integer with 0 <= delta <= 1000000000.
- All indices are valid and l <= r.
- Labels may become negative.
- Return exactly a list of integers, one answer per ('min', l, r) query, in the order those queries appear.
- The solution must handle the largest sizes in about a second.

Worked example:
range_min_xor_under_increments(4, [5, 1, 4, 2], [('dec', 0, 2, 10), ('inc', 3, 1), ('min', 0, 3), ('min', 1, 2)])
returns [-9, -9].
'''

ENTRY = "range_min_xor_under_increments"

def brute(n, a, queries):
    arr = list(a)
    answers = []
    for q in queries:
        op = q[0]
        if op == 'inc':
            _, i, delta = q
            arr[i] += delta
        elif op == 'dec':
            _, l, r, delta = q
            for j in range(l, r + 1):
                arr[j] -= delta
        elif op == 'min':
            _, l, r = q
            answers.append(min(arr[l:r + 1]))
        else:
            raise ValueError('unknown operation')
    return answers

def gen_small(rng):
    fixed = [
        (0, [], []),
        (1, [0], []),
        (1, [7], [('min', 0, 0)]),
        (2, [3, 7], [('min', 0, 1)]),
        (2, [3, 3], [('min', 0, 1)]),
        (3, [10, -1, 5], [('min', 0, 2)]),
        (3, [10, -1, 5], [('inc', 1, 2), ('min', 0, 2)]),
        (3, [10, -1, 5], [('dec', 0, 2, 4), ('min', 0, 2)]),
        (4, [1, 2, 3, 4], [('dec', 1, 2, 10), ('min', 0, 3)]),
        (4, [100, 100, 100, 100], [('inc', 0, 50), ('min', 0, 3)]),
        (5, [0, 0, 0, 0, 0], [('dec', 0, 4, 1), ('min', 0, 4)]),
        (5, [7, 7, 7, 7, 7], [('inc', 2, 100), ('min', 0, 4)]),
        (6, [9, 8, 7, 6, 5, 4], [('min', 2, 4)]),
        (6, [9, 8, 7, 6, 5, 4], [('inc', 0, 100), ('min', 0, 5)]),
        (6, [9, 8, 7, 6, 5, 4], [('dec', 0, 5, 20), ('min', 0, 5)]),
        (7, [5, 4, 3, 2, 1, 0, -1], [('min', 0, 6)]),
        (7, [5, 4, 3, 2, 1, 0, -1], [('inc', 6, 10), ('min', 0, 6)]),
        (7, [5, 4, 3, 2, 1, 0, -1], [('dec', 0, 6, 100), ('min', 0, 6)]),
        (8, [10 ** 9, -10 ** 9, 0, 5, -5, 10 ** 9, -10 ** 9, 7], [('min', 0, 7)]),
        (8, [10 ** 9, -10 ** 9, 0, 5, -5, 10 ** 9, -10 ** 9, 7], [('dec', 0, 7, 10 ** 9), ('min', 0, 7)]),
        (8, [10 ** 9, -10 ** 9, 0, 5, -5, 10 ** 9, -10 ** 9, 7], [('inc', 1, 10 ** 9), ('min', 0, 7)]),
        (9, [1, 2, 3, 4, 5, 6, 7, 8, 9], [('dec', 2, 6, 100), ('inc', 4, 1000), ('min', 0, 8)]),
        (9, [1, 2, 3, 4, 5, 6, 7, 8, 9], [('inc', 0, 10 ** 9), ('dec', 0, 8, 10 ** 9), ('min', 0, 8)]),
        (10, [-5] * 10, [('min', 0, 9)]),
        (10, [5] * 10, [('dec', 0, 9, 0), ('min', 0, 9)]),
        (10, [5] * 10, [('inc', 9, 0), ('min', 0, 9)]),
    ]
    result = list(fixed)
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(-30, 30) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 5)):
                op = rng.choice(['inc', 'dec', 'min'])
                if op == 'inc':
                    i = rng.randrange(n)
                    queries.append(('inc', i, rng.randint(0, 50)))
                elif op == 'dec':
                    l = rng.randrange(n)
                    r = rng.randrange(l, n)
                    queries.append(('dec', l, r, rng.randint(0, 50)))
                else:
                    l = rng.randrange(n)
                    r = rng.randrange(l, n)
                    queries.append(('min', l, r))
        result.append((n, a, queries))
    return result

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(-1000000, 1000000) for _ in range(n)]
        queries = []
        for _ in range(100000):
            op = rng.choice(['inc', 'dec', 'min'])
            if op == 'inc':
                i = rng.randrange(n)
                queries.append(('inc', i, rng.randint(0, 1000000)))
            elif op == 'dec':
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                queries.append(('dec', l, r, rng.randint(0, 1000000)))
            else:
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                queries.append(('min', l, r))
        tuples.append((n, a, queries))
    return tuples
