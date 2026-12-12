SPEC = '''
offline_range_chmin_lower_rank(a, ops)

Given a list a of n integers (0-based indices 0..n-1), define prefix_min[i] = min(a[0..i]).
An operation is a tuple:
- ('U', l, r, v): for every i with l <= i <= r, set prefix_min[i] = min(prefix_min[i], v).
- ('Q', l, r): ask for min(prefix_min[i] for i in [l, r]).
All operations are given in the order they must be applied. Return a list containing the answer to every 'Q' operation, in the order they appear.
Indices are 0-based and inclusive. a may be empty; ops may be empty; l <= r for every operation. Values are integers.
Limits: 0 <= n <= 200000, 0 <= len(ops) <= 200000, and |values| <= 10^9. The solution must handle the largest inputs in about one second.
Worked example: a=[5,2,4], ops=[('U',0,1,3),('Q',0,2),('Q',1,2)]
prefix_min initially [5,2,2]. After U(0,1,3): prefix_min becomes [3,2,2]. Q(0,2)=2 and Q(1,2)=2. Return [2,2].
'''

ENTRY = "offline_range_chmin_lower_rank"

def brute(a, ops):
    pm = list(a)
    m = None
    for i, x in enumerate(a):
        m = x if m is None else min(m, x)
        pm[i] = m
    ans = []
    for op in ops:
        if op[0] == 'U':
            _, l, r, v = op
            for i in range(l, r + 1):
                if v < pm[i]:
                    pm[i] = v
        elif op[0] == 'Q':
            _, l, r = op
            ans.append(min(pm[l:r + 1]))
        else:
            raise ValueError("unknown operation")
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([7], [('Q', 0, 0)]),
        ([5, 2, 4], [('U', 0, 1, 3), ('Q', 0, 2), ('Q', 1, 2)]),
        ([3, 3, 3], [('Q', 0, 2)]),
        ([10 ** 9, -10 ** 9, 10 ** 9], [('Q', 0, 2)]),
        ([1, 2, 3], [('U', 0, 2, 100), ('Q', 0, 2)]),
        ([5, 4, 3], [('U', 0, 2, 0), ('Q', 0, 2)]),
        ([9, 8, 7, 6], [('U', 1, 2, 0), ('Q', 0, 3)]),
        ([4, 1, 4, 1], [('U', 0, 3, 2), ('Q', 0, 3), ('Q', 0, 1), ('Q', 2, 3)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append(('U', l, r, rng.randint(-20, 20)))
            else:
                ops.append(('Q', l, r))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200_000
        a = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        ops = []
        for _ in range(200_000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append(('U', l, r, rng.randint(-10 ** 9, 10 ** 9)))
            else:
                ops.append(('Q', l, r))
        cases.append((a, ops))
    return cases
