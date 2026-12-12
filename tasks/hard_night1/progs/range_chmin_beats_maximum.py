SPEC = '''
range_chmin_beats_maximum(a, ops)

Maintain an integer array `a` under two kinds of operations:
- ['chmin', l, r, v]: for every index i with l <= i <= r, replace a[i] with min(a[i], v).
- ['max', l, r]: query the maximum value currently stored in a[l:r+1].

Return a list containing the result of every ['max', l, r] operation, in the order they appear.

Input limits: 0 <= len(a) <= 200000; 0 <= len(ops) <= 200000; indices are 0-based and inclusive; 0 <= a[i] <= 10^9; 0 <= v <= 10^9. The solution must handle the largest limits in about one second.

Example:
a = [5, 1, 9, 3]
ops = [['chmin', 0, 2, 4], ['max', 0, 3], ['chmin', 1, 3, 2], ['max', 0, 3]]
After the first chmin, a = [4, 1, 4, 3], so the first max query returns 4.
After the second chmin, a = [4, 1, 2, 2], so the second max query returns 4.
Return [4, 4].
'''

ENTRY = "range_chmin_beats_maximum"

def brute(a, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == 'chmin':
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif op[0] == 'max':
            _, l, r = op
            out.append(max(arr[l:r + 1]))
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([7], [['max', 0, 0]]),
        ([5, 5, 5], [['max', 0, 2]]),
        ([0, 0, 0], [['chmin', 0, 2, 10], ['max', 0, 2]]),
        ([10 ** 9, 10 ** 9], [['chmin', 0, 1, 0], ['max', 0, 1]]),
        ([3, 1, 2], [['chmin', 0, 2, 2], ['max', 0, 2]]),
        ([8, 2, 6], [['chmin', 0, 1, 5], ['max', 0, 2]]),
        ([4, 9, 1, 9], [['max', 0, 3]]),
        ([4, 9, 1, 9], [['chmin', 0, 3, 5], ['max', 0, 3]]),
        ([2, 2, 2, 2], [['chmin', 1, 2, 1], ['max', 0, 3]]),
        ([1], [['chmin', 0, 0, 100], ['max', 0, 0]]),
        ([100], [['chmin', 0, 0, 1], ['max', 0, 0]]),
        ([6, 3, 6, 3], [['chmin', 0, 3, 4], ['max', 0, 1], ['max', 2, 3]]),
        ([5, 5, 1, 1], [['chmin', 0, 1, 1], ['max', 0, 3]]),
        ([9, 8, 7, 6], [['chmin', 0, 3, 9], ['max', 0, 3]]),
        ([9, 8, 7, 6], [['chmin', 0, 3, 8], ['max', 0, 3]]),
        ([2, 7, 2, 7], [['chmin', 0, 3, 3], ['max', 0, 3]]),
        ([1, 2, 3, 4], [['chmin', 1, 2, 10], ['max', 0, 3]]),
        ([1, 2, 3, 4], [['chmin', 1, 2, 2], ['max', 0, 3]]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 10) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if n == 0:
                break
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            if rng.random() < 0.5:
                ops.append(['chmin', l, r, rng.randint(0, 10)])
            else:
                ops.append(['max', l, r])
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randrange(0, 10 ** 9 + 1) for _ in range(n)]
        ops = []
        for i in range(200000):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            if i % 2 == 0:
                ops.append(['chmin', l, r, rng.randrange(0, 10 ** 9 + 1)])
            else:
                ops.append(['max', l, r])
        cases.append((a, ops))
    return cases
