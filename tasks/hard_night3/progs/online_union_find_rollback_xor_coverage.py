SPEC = '''online_union_find_rollback_xor_coverage(n, operations)

Maintain disjoint sets over vertices 0..n-1 under online insertions, rollbacks, and XOR coverage queries.

Inputs:
- n: int, 1 <= n <= 200000.
- operations: list of tuples, length m, 0 <= m <= 200000. Each tuple is one of:
  ('add', i, v): add integer v to the multiset of vertex i. 0 <= i < n, 0 <= v < 2**31.
  ('union', i, j): merge the current sets containing i and j. 0 <= i, j < n.
  ('rollback', k): undo the last k add/union operations from the current history. k is a nonnegative integer not larger than the number of applied add/union operations. Rollback operations are not stored in the history and are not undone by later rollbacks. Queries are not stored in the history and are not undone by rollback.
  ('query', i, target): ask whether the XOR of all values in the current set containing i equals target. 0 <= i < n, 0 <= target < 2**31.

The XOR of an empty multiset is 0. Values may repeat. Union merges multisets; rollback restores the state after the remaining history.

Return: a list of integers, one per query operation in the order they are given, each 1 if the XOR equals target else 0.

Limits: n and m up to 200000, v and target up to 2**31-1. The solution must handle the largest inputs in about one second.

Worked example:
online_union_find_rollback_xor_coverage(3, [('add',0,1),('add',1,2),('add',2,3),('union',0,1),('union',1,2),('query',2,0),('rollback',2),('query',0,1)])
returns [1, 1].
'''

ENTRY = "online_union_find_rollback_xor_coverage"

def brute(n, operations):
    def find(parent, x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def rebuild(history):
        parent = list(range(n))
        values = [[] for _ in range(n)]
        for op in history:
            if op[0] == 'add':
                _, i, v = op
                values[i].append(v)
            elif op[0] == 'union':
                _, i, j = op
                ri, rj = find(parent, i), find(parent, j)
                if ri != rj:
                    parent[ri] = rj
        return parent, values

    history = []
    parent, values = rebuild(history)
    answers = []
    for op in operations:
        if op[0] in ('add', 'union'):
            history.append(op)
            parent, values = rebuild(history)
        elif op[0] == 'rollback':
            k = op[1]
            history = history[:len(history) - k]
            parent, values = rebuild(history)
        elif op[0] == 'query':
            _, i, target = op
            root = find(parent, i)
            x = 0
            for j in range(n):
                if find(parent, j) == root:
                    for v in values[j]:
                        x ^= v
            answers.append(1 if x == target else 0)
    return answers

def gen_small(rng):
    return [
        (1, []),
        (1, [('query', 0, 0)]),
        (1, [('add', 0, 5), ('query', 0, 5)]),
        (1, [('add', 0, 5), ('query', 0, 6)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('query', 0, 3)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('union', 0, 1), ('query', 0, 3)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('union', 0, 1), ('query', 1, 3)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('union', 0, 1), ('rollback', 2), ('query', 0, 3)]),
        (2, [('add', 0, 5), ('rollback', 1), ('query', 0, 5)]),
        (3, [('add', 0, 1), ('add', 1, 2), ('add', 2, 3), ('union', 0, 1), ('union', 1, 2), ('query', 2, 0)]),
        (3, [('add', 0, 1), ('add', 1, 2), ('add', 2, 3), ('union', 0, 1), ('union', 1, 2), ('query', 2, 1)]),
        (2, [('add', 0, 7), ('add', 0, 7), ('query', 0, 0)]),
        (2, [('add', 0, 7), ('add', 0, 7), ('query', 0, 7)]),
        (2, [('add', 0, 0), ('add', 1, 0), ('union', 0, 1), ('query', 0, 0)]),
        (2, [('add', 0, 2**31 - 1), ('add', 1, 2**31 - 1), ('union', 0, 1), ('query', 0, 0)]),
        (2, [('add', 0, 2**31 - 1), ('add', 1, 1), ('union', 0, 1), ('query', 0, 2**31 - 2)]),
        (4, [('add', 0, 1), ('add', 1, 2), ('add', 2, 4), ('add', 3, 8), ('union', 0, 1), ('union', 2, 3), ('query', 0, 3), ('query', 2, 12)]),
        (4, [('add', 0, 1), ('add', 1, 2), ('add', 2, 4), ('add', 3, 8), ('union', 0, 1), ('union', 2, 3), ('union', 1, 2), ('query', 0, 15)]),
        (2, [('union', 0, 1), ('add', 0, 9), ('query', 1, 9)]),
        (2, [('union', 0, 1), ('add', 0, 9), ('add', 1, 9), ('query', 0, 0)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('union', 0, 1), ('rollback', 3), ('query', 0, 3)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('union', 0, 1), ('rollback', 1), ('query', 0, 3)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('union', 0, 1), ('rollback', 2), ('query', 0, 3)]),
        (2, [('add', 0, 1), ('add', 1, 2), ('union', 0, 1), ('rollback', 2), ('query', 1, 2)]),
        (3, [('add', 0, 5), ('add', 1, 5), ('add', 2, 5), ('union', 0, 1), ('union', 1, 2), ('query', 2, 5)]),
        (3, [('add', 0, 5), ('add', 1, 5), ('add', 2, 5), ('union', 0, 1), ('union', 1, 2), ('query', 2, 0)]),
        (2, [('query', 0, 0), ('add', 0, 0), ('query', 0, 0)]),
        (2, [('add', 0, 1), ('query', 0, 1), ('rollback', 1), ('query', 0, 1)]),
        (2, [('add', 0, 1), ('add', 1, 1), ('union', 0, 1), ('query', 0, 0)]),
        (2, [('add', 0, 2), ('add', 1, 3), ('union', 0, 1), ('query', 0, 1)]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 200000
        ops = []
        applied = 0
        for _ in range(m):
            r = rng.random()
            if r < 0.35:
                i = rng.randrange(n)
                v = rng.randrange(0, 2**31)
                ops.append(('add', i, v))
                applied += 1
            elif r < 0.65:
                i = rng.randrange(n)
                j = rng.randrange(n)
                ops.append(('union', i, j))
                applied += 1
            elif r < 0.85:
                k = rng.randrange(0, applied + 1)
                ops.append(('rollback', k))
                applied -= k
            else:
                i = rng.randrange(n)
                target = rng.randrange(0, 2**31)
                ops.append(('query', i, target))
        cases.append((n, ops))
    return cases
