SPEC = '''
online_xor_prefix_threshold_query(n, a, ops)

Maintain a mutable array under point updates and answer, for given prefix lengths, whether the prefix xor has crossed a data-dependent threshold.

Input:
- n: nonnegative integer, length of a.
- a: list of n integers, each 0 <= a[i] < 2^30.
- ops: list of operations applied in order. Each operation is either
  ('set', i, x), meaning a[i] becomes x, or
  ('query', k), meaning answer a query at prefix length k.
  For set, 0 <= i < n and 0 <= x < 2^30. For query, 0 <= k <= n.

Definitions after all updates so far:
- P(k) = a[0] ^ a[1] ^ ... ^ a[k-1] for 0 <= k <= n, with P(0) = 0.
- T = P(n), the total xor of the current array.
- A query(k) returns True iff there exists j with 0 <= j <= k such that P(j) >= T; otherwise it returns False.

Return value:
- A list of booleans, one for each ('query', k) operation, in the order the queries appear.

Limits:
- n <= 200000.
- len(ops) <= 200000.
- Values are nonnegative integers below 2^30.
- The solution must handle the largest sizes in about a second.

Worked example:
online_xor_prefix_threshold_query(
    3,
    [1, 2, 4],
    [('query', 0), ('query', 1), ('query', 2), ('query', 3), ('set', 0, 6), ('query', 3)]
)
returns [False, False, False, True, True].
'''

ENTRY = "online_xor_prefix_threshold_query"

def brute(n, a, ops):
    a = list(a)
    out = []
    for op in ops:
        if op[0] == 'set':
            _, i, x = op
            a[i] = x
        else:
            _, k = op
            prefix = [0]
            cur = 0
            for j in range(k):
                cur ^= a[j]
                prefix.append(cur)
            total = 0
            for j in range(n):
                total ^= a[j]
            out.append(any(v >= total for v in prefix))
    return out

def gen_small(rng):
    cases = [
        (0, [], [('query', 0)]),
        (1, [0], [('query', 0), ('query', 1)]),
        (1, [5], [('query', 0), ('query', 1)]),
        (2, [1, 2], [('query', 0), ('query', 1), ('query', 2)]),
        (2, [1, 2], [('set', 0, 3), ('query', 2)]),
        (3, [1, 2, 4], [('query', 0), ('query', 1), ('query', 2), ('query', 3), ('set', 0, 6), ('query', 3)]),
        (3, [7, 7, 7], [('query', 0), ('query', 1), ('query', 2), ('query', 3)]),
        (4, [0, 0, 0, 0], [('query', 0), ('query', 1), ('query', 2), ('query', 3), ('query', 4)]),
        (4, [(1 << 30) - 1, (1 << 30) - 1, 0, 1], [('query', 0), ('query', 4)]),
        (5, [3, 5, 7, 9, 11], [('set', 2, 0), ('query', 5)]),
        (2, [2, 3], [('set', 1, 2), ('query', 2)]),
        (3, [8, 4, 2], [('set', 0, 0), ('set', 1, 0), ('set', 2, 0), ('query', 3)]),
    ]
    for _ in range(28):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 31) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(1, 9)):
            if n > 0 and rng.random() < 0.4:
                ops.append(('set', rng.randrange(n), rng.randint(0, 31)))
            else:
                ops.append(('query', rng.randint(0, n)))
        cases.append((n, a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, (1 << 30) - 1) for _ in range(n)]
        ops = []
        for _ in range(200000):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randint(0, (1 << 30) - 1)))
            else:
                ops.append(('query', rng.randrange(n + 1)))
        cases.append((n, a, ops))
    return cases
