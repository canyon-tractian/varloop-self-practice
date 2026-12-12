SPEC = '''
sliding_window_median_with_dynamic_deletions(values, window, operations)

Given a list `values` of n integers and an integer `window` k (1 <= k <= n), and a list `operations`, compute the exact median of every length-k sliding window of the current array, ignoring positions marked deleted by lazy deletions.

Operations are applied in order:
- ('set', i, x): change values[i] to x.
- ('delete', i): mark index i as deleted. Deleting an already deleted index is a no-op. There is no restore operation.

For each start s in 0..n-k, consider the multiset {values[i] : s <= i < s+k and i is not deleted}. If the multiset is empty, append None. Otherwise sort it; if its size is odd return float(middle element), otherwise return float((left + right) / 2). Return a list of length n-k+1 with these medians in increasing start order. Values may be zero; a value with zero frequency in a window must not be selected. Ties are handled by sorted order.

Input limits: n up to 50000, 1 <= k <= n, at most 500 operations, and values are integers in [-1000000000, 1000000000]. The solution must handle the largest inputs in about one second.

Worked example:
values = [1, 2, 3, 4], window = 2, operations = [('delete', 1)]
Current array: [1, 2, 3, 4], deleted indices: {1}.
Windows:
start 0: indices 0,1 -> non-deleted values [1], median 1.0
start 1: indices 1,2 -> non-deleted values [3], median 3.0
start 2: indices 2,3 -> non-deleted values [3,4], median 3.5
Return [1.0, 3.0, 3.5].
'''

ENTRY = "sliding_window_median_with_dynamic_deletions"

def brute(values, window, operations):
    a = list(values)
    deleted = [False] * len(a)
    for op in operations:
        kind = op[0]
        if kind == 'set':
            a[op[1]] = op[2]
        elif kind == 'delete':
            deleted[op[1]] = True
        else:
            raise ValueError('unknown operation')
    n = len(a)
    k = window
    out = []
    for start in range(0, n - k + 1):
        vals = [a[i] for i in range(start, start + k) if not deleted[i]]
        if not vals:
            out.append(None)
            continue
        s = sorted(vals)
        m = len(s)
        if m % 2:
            out.append(float(s[m // 2]))
        else:
            out.append((s[m // 2 - 1] + s[m // 2]) / 2)
    return out

def gen_small(rng):
    cases = [
        ([5], 1, []),
        ([5], 1, [('delete', 0)]),
        ([1, 2, 3, 4], 2, []),
        ([1, 2, 3, 4], 4, []),
        ([10, 10, 10, 10], 2, []),
        ([0, 0, 0], 2, []),
        ([-100, 100, -100, 100], 2, []),
        ([1, 1, 2, 2], 2, []),
        ([1, 2, 3, 4, 5], 3, [('set', 2, 100)]),
        ([7, 7, 8, 8, 9], 3, [('delete', 0), ('delete', 0)]),
        ([5, 5, 5, 5, 5], 5, [('delete', 0), ('delete', 1), ('delete', 2), ('delete', 3), ('delete', 4)]),
        ([1, 2, 3], 2, [('set', 0, 100), ('delete', 2)]),
        ([2, 4, 6, 8], 4, [('set', 1, 1)]),
        ([9, 8, 7, 6, 5, 4], 3, [('delete', 2)]),
    ]
    for _ in range(13):
        n = rng.randint(1, 6)
        k = rng.randint(1, n)
        values = [rng.randint(-5, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 5)):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randint(-5, 5)))
            else:
                ops.append(('delete', rng.randrange(n)))
        cases.append((values, k, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        k = 2000
        values = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        ops = []
        for _ in range(500):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randint(-1000000000, 1000000000)))
            else:
                ops.append(('delete', rng.randrange(n)))
        cases.append((values, k, ops))
    return cases
