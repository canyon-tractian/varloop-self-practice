SPEC = '''
range_chmin_segment_tree_order_statistic_batch(a, ops)

Given an integer array a of length n and a list ops of m operations, process the operations in order.

Operation format:
- [1, l, r, v]: inclusive 0-based range chmin. For every index i with l <= i <= r, set a[i] = min(a[i], v).
- [2, l, r, k]: inclusive 0-based range kth-order statistic query. Find the kth smallest value in a[l..r], where k is 1-based. Append that value to the output list.

Return a list of integers: the answers to all type-2 operations, in the order they appear.

Rules:
- 1 <= n <= 10000.
- 1 <= m <= 10000.
- 0 <= a[i] <= 10^9.
- For type 1, 0 <= v <= 10^9.
- For type 2, 1 <= k <= r - l + 1.
- l <= r for every operation.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [5, 1, 4, 1]
ops = [[1, 0, 2, 2], [2, 0, 3, 2], [2, 0, 3, 4]]
After the chmin operation, a = [2, 1, 2, 1].
The 2nd smallest value over [0, 3] is 1, and the 4th smallest value is 2.
Return [1, 2].
'''

ENTRY = "range_chmin_segment_tree_order_statistic_batch"

def brute(a, ops):
    a = list(a)
    out = []
    for op in ops:
        if op[0] == 1:
            _, l, r, v = op
            for i in range(l, r + 1):
                if a[i] > v:
                    a[i] = v
        else:
            _, l, r, k = op
            vals = sorted(a[l:r + 1])
            out.append(vals[k - 1])
    return out

def gen_small(rng):
    cases = [
        ([7], [[2, 0, 0, 1]]),
        ([9], [[1, 0, 0, 3], [2, 0, 0, 1]]),
        ([5, 5, 5], [[2, 0, 2, 2]]),
        ([3, 1, 2, 1, 3], [[2, 0, 4, 3]]),
        ([0, 10 ** 9, 5], [[2, 0, 2, 2]]),
        ([2, 1], [[1, 0, 1, 10], [2, 0, 1, 1]]),
        ([8, 8], [[1, 0, 1, 4], [2, 0, 1, 2]]),
        ([4, 1, 3], [[1, 0, 2, 2], [2, 0, 2, 1], [2, 0, 2, 3]]),
        ([9, 2, 7], [[2, 0, 2, 3]]),
        ([9, 2, 7], [[2, 0, 2, 1]]),
        ([10, 20, 30, 40], [[2, 1, 2, 1], [2, 1, 2, 2]]),
        ([5, 5, 5, 5], [[1, 1, 2, 1], [2, 0, 3, 2]]),
        ([10 ** 9, 10 ** 9], [[1, 0, 1, 10 ** 9], [2, 0, 1, 1]]),
        ([3, 4], [[1, 0, 1, 0], [2, 0, 1, 2]]),
        ([2, 2, 2], [[2, 0, 2, 2]]),
        ([6, 6, 6], [[1, 0, 2, 6], [2, 0, 2, 3]]),
        ([8, 2, 7, 1], [[1, 0, 3, 3], [2, 0, 3, 2], [1, 0, 1, 1], [2, 0, 3, 1]]),
        ([1, 2, 3, 4, 5], [[1, 1, 3, 2], [2, 0, 4, 2], [2, 0, 4, 4]]),
        ([4, 4, 4, 4], [[1, 0, 3, 4], [2, 0, 3, 1], [2, 0, 3, 4]]),
        ([2, 9, 2, 9], [[2, 0, 3, 2], [1, 0, 3, 3], [2, 0, 3, 2]]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 5)
        a = [rng.randint(0, 5) for _ in range(n)]
        m = rng.randint(1, 6)
        ops = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append([1, l, r, rng.randint(0, 5)])
            else:
                ops.append([2, l, r, rng.randint(1, r - l + 1)])
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 10000
        m = 10000
        a = [rng.randint(0, 1000) for _ in range(n)]
        ops = [[2, 0, n - 1, 1], [1, 0, n - 1, 1000]]
        while len(ops) < m:
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append([1, l, r, rng.randint(0, 1000)])
            else:
                ops.append([2, l, r, rng.randint(1, r - l + 1)])
        cases.append((a, ops))
    return cases
