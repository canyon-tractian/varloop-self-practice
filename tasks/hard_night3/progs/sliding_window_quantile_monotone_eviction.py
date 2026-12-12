import random

SPEC = '''
sliding_window_quantile_monotone_eviction(A, w, k, operations)

A is a list of n integers. w is the window size, with 1 <= w <= n. k is a 1-based rank, with 1 <= k <= w. operations is a list of operations applied in order. Each operation is either ('set', i, x), meaning set A[i] to integer x, or ('query', i), meaning ask for the kth smallest element of the window A[i:i + w]. Query starts are nondecreasing across query operations. Return a list containing the answer to each query operation, in order.

Input limits: n <= 200000, w <= 1000, k <= w, and the number of operations q <= 200000. Values are integers in [-1000000000, 1000000000]. A good solution must process all three large test cases in about one second.

Worked example: A = [5, 1, 4, 2, 3], w = 3, k = 2, operations = [('query', 0), ('set', 1, 9), ('query', 0), ('query', 1)]. The answers are 4, 5, and 4, so the return value is [4, 5, 4].
'''

ENTRY = "sliding_window_quantile_monotone_eviction"

def brute(A, w, k, operations):
    a = list(A)
    out = []
    for op in operations:
        if op[0] == 'set':
            _, i, x = op
            a[i] = x
        else:
            _, i = op
            window = sorted(a[i:i + w])
            out.append(window[k - 1])
    return out

def gen_small(rng):
    return [
        ([7], 1, 1, []),
        ([7], 1, 1, [('query', 0)]),
        ([3, 1, 2], 2, 1, [('query', 0), ('query', 1)]),
        ([3, 1, 2], 2, 2, [('query', 0), ('query', 1)]),
        ([5, 5, 5], 3, 2, [('query', 0)]),
        ([1, 2, 3, 4, 5], 3, 2, [('query', 0), ('query', 1), ('query', 2)]),
        ([1, 2, 3, 4, 5], 3, 2, [('query', 0), ('set', 2, 10), ('query', 0), ('query', 1)]),
        ([9, 8, 7, 6, 5], 2, 1, [('query', 0), ('query', 1), ('query', 2), ('query', 3)]),
        ([9, 8, 7, 6, 5], 2, 2, [('query', 0), ('query', 1), ('query', 2), ('query', 3)]),
        ([-5, -1, 0, 10], 2, 1, [('query', 0), ('query', 1), ('query', 2)]),
        ([-5, -1, 0, 10], 2, 2, [('query', 0), ('query', 1), ('query', 2)]),
        ([4, 4, 4, 4], 4, 4, [('query', 0)]),
        ([4, 4, 4, 4], 4, 1, [('query', 0)]),
        ([2, 2, 2, 2], 2, 1, [('query', 0), ('query', 1), ('query', 2)]),
        ([1, 9, 1, 9], 2, 1, [('query', 0), ('query', 1), ('query', 2)]),
        ([1, 9, 1, 9], 2, 2, [('query', 0), ('query', 1), ('query', 2)]),
        ([10, 20, 30, 40], 3, 3, [('query', 0), ('query', 1)]),
        ([10, 20, 30, 40], 3, 1, [('query', 0), ('query', 1)]),
        ([10, 20, 30, 40], 3, 2, [('query', 0), ('query', 1)]),
        ([1, 2, 3, 4, 5, 6], 4, 2, [('query', 0), ('query', 1), ('query', 2)]),
        ([1, 2, 3, 4, 5, 6], 4, 3, [('query', 0), ('query', 1), ('query', 2)]),
        ([1, 2, 3, 4, 5, 6], 4, 4, [('query', 0), ('query', 1), ('query', 2)]),
        ([1, 2, 3, 4, 5, 6], 4, 1, [('query', 0), ('query', 1), ('query', 2)]),
        ([100, -100, 50, -50], 2, 1, [('query', 0), ('query', 1), ('query', 2)]),
        ([100, -100, 50, -50], 2, 2, [('query', 0), ('query', 1), ('query', 2)]),
        ([7, 7, 8, 8, 9], 3, 2, [('query', 0), ('query', 1), ('query', 2)]),
        ([7, 7, 8, 8, 9], 3, 1, [('query', 0), ('query', 1), ('query', 2)]),
        ([7, 7, 8, 8, 9], 3, 3, [('query', 0), ('query', 1), ('query', 2)]),
        ([5, 1, 4, 1, 5], 5, 3, [('query', 0)]),
        ([5, 1, 4, 1, 5], 5, 1, [('query', 0)]),
        ([5, 1, 4, 1, 5], 5, 5, [('query', 0)]),
    ]

def gen_large(rng):
    n = 200000
    w = 1000
    q = 200000
    max_start = n - w
    cases = []
    for k in (1, 500, 1000):
        A = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        ops = []
        qs = 0
        for i in range(q):
            if i % 2 == 0:
                ops.append(('set', rng.randrange(n), rng.randint(-1000000000, 1000000000)))
            else:
                qs = min(max_start, qs + rng.choice([0, 1, 2]))
                ops.append(('query', qs))
        cases.append((A, w, k, ops))
    return cases
