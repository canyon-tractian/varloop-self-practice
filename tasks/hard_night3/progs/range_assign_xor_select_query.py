SPEC = '''range_assign_xor_select_query(n, initial, ops, queries)

You are given an array a of length n. Initially a[i] = initial[i] for 0 <= i < n.

Process ops in the given order. Each operation is a tuple:
- ('set', l, r, value): for every i with l <= i <= r, set a[i] = value.
- ('inc', l, r, delta): for every i with l <= i <= r, add delta to a[i].

Indices are inclusive. Indices satisfy 0 <= l <= r < n.

Each query is a tuple (l, k), where 0 <= l < n and 1 <= k <= n - l. It asks for the kth smallest element of the suffix a[l:] (1-based k). Return a list of integers, one answer per query, in the same order as queries.

Limits: n, len(ops), and len(queries) are each at most 6000. initial values, set values, and deltas are integers in [-10^9, 10^9]. The solution must handle the largest allowed cases in about a second.

Worked example:
n = 4
initial = [5, 1, 4, 2]
ops = [('inc', 0, 1, 10), ('set', 2, 3, 7)]
queries = [(0, 1), (0, 4), (2, 1)]

After the operations, a = [15, 11, 7, 7].
Answers:
- (0, 1): smallest of [15, 11, 7, 7] is 7.
- (0, 4): largest of [15, 11, 7, 7] is 15.
- (2, 1): smallest of [7, 7] is 7.

Return [7, 15, 7].
'''

ENTRY = "range_assign_xor_select_query"

def brute(n, initial, ops, queries):
    a = list(initial)
    for op in ops:
        kind = op[0]
        if kind == 'set':
            _, l, r, value = op
            for i in range(l, r + 1):
                a[i] = value
        elif kind == 'inc':
            _, l, r, delta = op
            for i in range(l, r + 1):
                a[i] += delta
        else:
            raise ValueError("unknown operation")
    answers = []
    for l, k in queries:
        suffix = sorted(a[l:])
        answers.append(suffix[k - 1])
    return answers

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [5], [], [(0, 1)]),
        (3, [3, 1, 2], [], [(0, 1), (0, 2), (0, 3), (1, 1), (2, 1)]),
        (4, [5, 5, 5, 5], [], [(0, 1), (0, 2), (0, 3), (0, 4)]),
        (5, [10, -5, 0, 7, -5], [('inc', 0, 4, 1)], [(0, 1), (0, 5)]),
        (4, [1, 2, 3, 4], [('set', 0, 3, 9)], [(0, 1), (0, 4)]),
        (6, [0, 0, 0, 0, 0, 0], [('inc', 1, 4, 2)], [(0, 1), (0, 6)]),
        (5, [100, -100, 0, 50, -50], [('inc', 0, 2, 10), ('set', 3, 4, 7)], [(0, 1), (0, 3), (0, 5), (2, 2)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        initial = [rng.randint(-5, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append(('set', l, r, rng.randint(-5, 5)))
            else:
                ops.append(('inc', l, r, rng.randint(-3, 3)))
        queries = []
        for _ in range(rng.randint(1, 4)):
            l = rng.randint(0, n - 1)
            k = rng.randint(1, n - l)
            queries.append((l, k))
        cases.append((n, initial, ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 6000
        initial = [rng.randint(-1000, 1000) for _ in range(n)]
        ops = []
        for _ in range(6000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append(('set', l, r, rng.randint(-1000, 1000)))
            else:
                ops.append(('inc', l, r, rng.randint(-5, 5)))
        queries = []
        for _ in range(6000):
            l = rng.randint(0, n - 1)
            k = rng.randint(1, n - l)
            queries.append((l, k))
        cases.append((n, initial, ops, queries))
    return cases
