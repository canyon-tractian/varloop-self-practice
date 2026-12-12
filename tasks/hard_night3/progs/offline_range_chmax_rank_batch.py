SPEC = '''
offline_range_chmax_rank_batch: Answer offline range chmax updates with point rank queries over a static multiset.

Function signature:
    offline_range_chmax_rank_batch(a, ops)

Input:
    a: list of n integers, the initial multiset, 0 <= n <= 150000.
    ops: list of m operations, 0 <= m <= 150000. Each operation is a tuple:
        ('chmax', l, r, v): for every index i with l <= i <= r, set a[i] = max(a[i], v).
            0 <= l <= r < n, and v is an integer.
        ('rank', x): query the current multiset and return the number of current elements strictly less than x.

Return value:
    A list of integers, one answer per 'rank' operation, in the order those operations appear in ops.

Rules:
    - Operations are applied in the given order.
    - Values only increase through 'chmax' operations.
    - Rank queries count elements strictly less than x.
    - All integers are in [-1000000000, 1000000000].
    - The solution must handle n = m = 150000 in about one second.

Worked example:
    a = [5, 1, 4, 4]
    ops = [
        ('chmax', 0, 2, 3),
        ('rank', 4),
        ('chmax', 1, 3, 5),
        ('rank', 5),
        ('rank', 6),
    ]
    After the first update, the array is [5, 3, 4, 4].
    rank(4) = 1.
    After the second update, the array is [5, 5, 5, 5].
    rank(5) = 0.
    rank(6) = 4.
    Return [1, 0, 4].
'''

ENTRY = "offline_range_chmax_rank_batch"

def brute(a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        if op[0] == 'chmax':
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] < v:
                    arr[i] = v
        elif op[0] == 'rank':
            x = op[1]
            answers.append(sum(1 for y in arr if y < x))
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [('rank', 0)]),
        ([7], []),
        ([7], [('rank', 7), ('rank', 8), ('rank', 6)]),
        ([3, 3, 3], [('rank', 3), ('rank', 4)]),
        ([1, 2, 3, 4], [('chmax', 0, 3, 10), ('rank', 11), ('rank', 10)]),
        ([10, 9, 8, 7], [('chmax', 0, 1, 5), ('rank', 6)]),
        ([5, 5, 1, 1], [('chmax', 0, 3, 2), ('rank', 2), ('rank', 3)]),
        ([0], [('chmax', 0, 0, 0), ('rank', 1)]),
        ([-5, -1, -5], [('chmax', 0, 2, -2), ('rank', 0), ('rank', -2)]),
        ([2, 2, 2, 2], [('chmax', 1, 2, 1), ('rank', 2)]),
        ([4, 1, 4, 1], [('chmax', 0, 3, 3), ('rank', 4), ('rank', 3)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(-5, 5) for _ in range(n)]
        m = rng.randint(0, 6)
        ops = []
        for _ in range(m):
            if n == 0 or rng.random() < 0.45:
                ops.append(('rank', rng.randint(-6, 6)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(-5, 5)
                ops.append(('chmax', l, r, v))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        m = 150000
        a = [rng.randint(0, 1000000000) for _ in range(n)]
        ops = []
        for _ in range(m):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 1000000000)
                ops.append(('chmax', l, r, v))
            else:
                x = rng.randint(0, 1000000000)
                ops.append(('rank', x))
        cases.append((a, ops))
    return cases
