SPEC = '''persistent_rank_select_xor_batch(a, queries) -> list

Given a list `a` of `n` nonnegative integers and a list `queries` of query tuples, answer all queries in order.

For a query `(op, l, r, x)` with `0 <= l <= r < n`, `0 <= x < 2**20`, and `op` in `{'count', 'select'}`, consider the prefix XORs of the subarray `a[l:r+1]`:
    s_t = a[l] ^ a[l+1] ^ ... ^ a[t]   for t from l to r.

Return one answer per query, in the same order:
    'count': the number of t in [l, r] such that s_t == x.
    'select': the smallest t in [l, r] such that s_t == x, or -1 if none exists.

Rules:
    - `a` contains `n` integers with `0 <= a[i] < 2**20`.
    - `queries` contains `m` valid query tuples; `0 <= l <= r < n`.
    - `n <= 30000`, `m <= 30000`.
    - The solution must handle the largest sizes in about one second.
    - Return a plain list of ints, one per query.

Worked example:
    a = [1, 2, 3]
    queries = [('count', 0, 2, 0), ('select', 0, 2, 0), ('count', 0, 2, 1), ('select', 0, 2, 1)]
    returns [1, 2, 1, 0]
    because the prefix XORs are [1, 3, 0].
'''

ENTRY = "persistent_rank_select_xor_batch"

def brute(a, queries):
    answers = []
    for query in queries:
        op, l, r, x = query
        running = 0
        count = 0
        found = -1
        for t in range(l, r + 1):
            running ^= a[t]
            if running == x:
                count += 1
                if found == -1:
                    found = t
        if op == 'count':
            answers.append(count)
        elif op == 'select':
            answers.append(found)
        else:
            raise ValueError('unknown operation: %r' % (op,))
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [('count', 0, 0, 0), ('select', 0, 0, 0), ('select', 0, 0, 1)]),
        ([5], [('count', 0, 0, 5), ('select', 0, 0, 5), ('select', 0, 0, 6)]),
        ([3, 3], [('count', 0, 1, 0), ('select', 0, 1, 0), ('count', 0, 1, 3), ('select', 0, 1, 3)]),
        ([7, 8, 15], [('count', 0, 2, 0), ('select', 0, 2, 0), ('count', 0, 2, 7), ('select', 0, 2, 7)]),
        ([2**20 - 1, 2**20 - 1, 2**20 - 1], [('count', 0, 2, 2**20 - 1), ('select', 0, 2, 2**20 - 1), ('select', 0, 2, 0)]),
        ([1, 2, 3, 4], [('count', 0, 3, 0), ('select', 0, 3, 0), ('count', 1, 2, 1), ('select', 1, 2, 1)]),
        ([9, 9, 9, 9], [('count', 0, 3, 9), ('select', 0, 3, 9), ('count', 0, 3, 0), ('select', 0, 3, 0)]),
        ([4, 5, 1, 6], [('count', 0, 3, 4), ('select', 0, 3, 4), ('count', 1, 2, 5), ('select', 1, 2, 5)]),
        ([2, 3, 1, 2, 3], [('count', 0, 4, 0), ('select', 0, 4, 0), ('count', 0, 4, 2), ('select', 0, 4, 2)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 5)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            op = rng.choice(['count', 'select'])
            x = rng.randint(0, 15)
            queries.append((op, l, r, x))
        cases.append((a, queries))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        m = 30000
        a = [rng.randint(0, 2**20 - 1) for _ in range(n)]
        queries = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            op = rng.choice(['count', 'select'])
            x = rng.randint(0, 2**20 - 1)
            queries.append((op, l, r, x))
        cases.append((a, queries))
    return cases
