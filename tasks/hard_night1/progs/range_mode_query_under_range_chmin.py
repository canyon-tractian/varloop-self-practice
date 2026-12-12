import random

SPEC = '''
range_mode_query_under_range_chmin(n, initial, ops)

You are given an array A of length n. Initially A equals initial.
Ops are applied in order. An op is either:
- ('chmin', l, r, x): for every index i with l <= i <= r, set A[i] = min(A[i], x).
- ('query', l, r): ask for the majority frequency of values in A[l..r], i.e. the largest count of any one value occurring in that subarray.

Return a list of integers, one answer per query op, in query order. If there are no query ops, return [].
Indices are 0-based and inclusive. Ranges are nonempty. initial has length n. All initial values and all chmin x values are integers in [0, 3]. n <= 100000 and len(ops) <= 100000. The solution must handle the largest sizes in about one second.

Worked example:
n = 5
initial = [1, 2, 1, 2, 1]
ops = [('chmin', 0, 4, 1), ('query', 0, 4), ('chmin', 0, 2, 0), ('query', 0, 4), ('query', 1, 3)]
Output: [5, 3, 2]
'''

ENTRY = "range_mode_query_under_range_chmin"


def brute(n, initial, ops):
    a = list(initial)
    answers = []
    for op in ops:
        if op[0] == 'chmin':
            _, l, r, x = op
            for i in range(l, r + 1):
                if a[i] > x:
                    a[i] = x
        elif op[0] == 'query':
            _, l, r = op
            counts = {}
            for i in range(l, r + 1):
                counts[a[i]] = counts.get(a[i], 0) + 1
            answers.append(max(counts.values()))
        else:
            raise ValueError("unknown op")
    return answers


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [5], []),
        (1, [5], [('query', 0, 0)]),
        (2, [1, 1], [('query', 0, 1)]),
        (2, [1, 2], [('query', 0, 1)]),
        (3, [0, 0, 0], [('chmin', 0, 2, 0), ('query', 0, 2)]),
        (3, [2, 2, 2], [('chmin', 0, 2, 1), ('query', 0, 2)]),
        (3, [2, 1, 2], [('chmin', 0, 2, 1), ('query', 0, 2)]),
        (4, [1, 2, 1, 2], [('query', 0, 3)]),
        (4, [1, 2, 1, 2], [('chmin', 0, 1, 0), ('query', 0, 3)]),
        (5, [3, 3, 2, 2, 3], [('chmin', 0, 4, 2), ('query', 0, 4)]),
        (5, [3, 3, 2, 2, 3], [('chmin', 0, 2, 2), ('query', 0, 4)]),
        (5, [3, 3, 2, 2, 3], [('chmin', 0, 2, 1), ('query', 0, 4)]),
        (6, [0, 1, 0, 1, 0, 1], [('query', 0, 5)]),
        (6, [0, 1, 0, 1, 0, 1], [('chmin', 0, 5, 0), ('query', 0, 5)]),
        (6, [0, 1, 0, 1, 0, 1], [('chmin', 0, 2, 1), ('query', 0, 5)]),
        (6, [0, 1, 0, 1, 0, 1], [('chmin', 0, 2, 0), ('query', 0, 5)]),
        (4, [2, 1, 2, 1], [('chmin', 0, 3, 1), ('query', 0, 3)]),
        (4, [2, 1, 2, 1], [('chmin', 0, 1, 1), ('query', 0, 3)]),
        (7, [1, 2, 3, 1, 2, 3, 4], [('query', 0, 6)]),
        (7, [1, 2, 3, 1, 2, 3, 1], [('chmin', 0, 6, 1), ('query', 0, 6)]),
        (7, [1, 2, 3, 1, 2, 3, 1], [('chmin', 0, 3, 2), ('query', 0, 6)]),
        (2, [5, 5], [('chmin', 0, 1, 4), ('query', 0, 1)]),
        (2, [5, 5], [('chmin', 0, 0, 4), ('query', 0, 1)]),
        (3, [4, 4, 4], [('chmin', 0, 1, 2), ('query', 0, 2)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 5)
        initial = [rng.randint(0, 3) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append(('chmin', l, r, rng.randint(0, 3)))
            else:
                ops.append(('query', l, r))
        cases.append((n, initial, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        initial = [rng.randint(0, 3) for _ in range(n)]
        ops = []
        for i in range(100000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if i % 2 == 0:
                ops.append(('chmin', l, r, rng.randint(0, 3)))
            else:
                ops.append(('query', l, r))
        cases.append((n, initial, ops))
    return cases
