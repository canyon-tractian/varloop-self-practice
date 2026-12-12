import random

SPEC = '''
range_chmin_segment_tree_threshold_batch(n, a, ops)

You are given an integer array a of length n and a list ops of operations.
Ranges are inclusive and 0-based. Operations are applied strictly in order.

Operation forms:
- ('chmin', l, r, x): for every index i with l <= i <= r, set a[i] = min(a[i], x).
- ('set', i, x): set a[i] = x.
- ('query', l, r): append min(a[l:r+1]) to the answers list.

The function returns a tuple (answers, final_array), where answers is a list of integers
containing the query results in the order the query operations were seen, and
final_array is the array after all operations have been applied.

Constraints:
- 0 <= n <= 100000
- len(a) == n
- -10**9 <= a[i] <= 10**9
- 0 <= len(ops) <= 100000
- x in operations is in [-10**9, 10**9]
- All range endpoints and indices are valid.
- The solution must handle the largest inputs in about one second.

Worked example:
range_chmin_segment_tree_threshold_batch(
    4,
    [5, 1, 4, 2],
    [('chmin', 0, 2, 3), ('set', 3, 0), ('query', 0, 3), ('chmin', 1, 3, 2), ('query', 0, 3)]
)
returns ((0, 0), [3, 1, 2, 0]).
'''

ENTRY = "range_chmin_segment_tree_threshold_batch"


def brute(n, a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        kind = op[0]
        if kind == 'chmin':
            _, l, r, x = op
            for i in range(l, r + 1):
                if arr[i] > x:
                    arr[i] = x
        elif kind == 'set':
            _, i, x = op
            arr[i] = x
        elif kind == 'query':
            _, l, r = op
            answers.append(min(arr[l:r + 1]))
        else:
            raise ValueError('unknown operation')
    return answers, arr


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], []),
        (1, [7], [('query', 0, 0)]),
        (3, [3, 1, 2], [('query', 0, 2)]),
        (4, [2, 2, 2, 2], [('query', 0, 3)]),
        (3, [5, 1, 4], [('chmin', 0, 2, 2), ('query', 0, 2)]),
        (2, [10, 20], [('chmin', 0, 1, 5), ('set', 0, 7), ('query', 0, 1)]),
        (2, [10 ** 9, -10 ** 9], [('chmin', 0, 1, 0), ('query', 0, 1)]),
        (3, [-5, -1, -10], [('chmin', 0, 2, -2), ('query', 0, 2)]),
        (2, [4, 4], [('set', 0, 9), ('set', 1, 9), ('query', 0, 1)]),
        (5, [1, 2, 3, 4, 5], [('chmin', 1, 3, 10), ('query', 0, 4)]),
        (5, [1, 2, 3, 4, 5], [('chmin', 1, 3, 2), ('query', 0, 4)]),
        (2, [0, 0], [('set', 0, -100), ('query', 0, 1)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        a = [rng.randint(-5, 5) for _ in range(n)]
        ops = []
        if n:
            for _ in range(rng.randint(0, 8)):
                kind = rng.choice(['chmin', 'set', 'query'])
                if kind == 'chmin':
                    l = rng.randint(0, n - 1)
                    r = rng.randint(l, n - 1)
                    x = rng.randint(-5, 5)
                    ops.append(('chmin', l, r, x))
                elif kind == 'set':
                    i = rng.randint(0, n - 1)
                    x = rng.randint(-5, 5)
                    ops.append(('set', i, x))
                else:
                    l = rng.randint(0, n - 1)
                    r = rng.randint(l, n - 1)
                    ops.append(('query', l, r))
        cases.append((n, a, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        ops = []
        for _ in range(100000):
            kind = rng.choice(['chmin', 'set', 'query'])
            if kind == 'chmin':
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(-10 ** 9, 10 ** 9)
                ops.append(('chmin', l, r, x))
            elif kind == 'set':
                i = rng.randint(0, n - 1)
                x = rng.randint(-10 ** 9, 10 ** 9)
                ops.append(('set', i, x))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(('query', l, r))
        cases.append((n, a, ops))
    return cases
