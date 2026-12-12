SPEC = '''
lowbit_prefix_chmin_batch(n, a, ops)

You are given an array of length n and a sequence of interleaved operations.

Arguments:
- n: integer, the number of array elements.
- a: list of n integers, the initial array values.
- ops: list of operations. Each operation is a tuple:
  - ('chmin', l, r, x): for every 1-indexed position i with l <= i <= r, set a[i] = min(a[i], x).
  - ('query', p, k): ask for the kth smallest value in the prefix a[1..p].

Rules:
- Indices are 1-based.
- For 'chmin', 1 <= l <= r <= n.
- For 'query', 1 <= p <= n and 1 <= k <= p.
- Values and x are integers between -10^9 and 10^9 inclusive.
- Return a list of integers: the answers to all 'query' operations, in the order they appear in ops.
- Do not modify or return the array.

Limits:
- n <= 150000.
- len(ops) <= 150000.
- The solution must handle the largest sizes in about one second.

Worked example:
lowbit_prefix_chmin_batch(4, [5, 1, 4, 2], [('chmin', 1, 3, 3), ('query', 4, 2), ('query', 2, 1)])
returns [2, 1].
After the chmin operation the array is [3, 1, 3, 2]. The 2nd smallest value in the full prefix is 2, and the 1st smallest value in the prefix [3, 1] is 1.
'''

ENTRY = "lowbit_prefix_chmin_batch"

def brute(n, a, ops):
    arr = list(a)
    if len(arr) != n:
        raise ValueError("length mismatch")
    out = []
    for op in ops:
        if op[0] == 'chmin':
            _, l, r, x = op
            for i in range(l - 1, r):
                if arr[i] > x:
                    arr[i] = x
        elif op[0] == 'query':
            _, p, k = op
            vals = sorted(arr[:p])
            out.append(vals[k - 1])
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], [('query', 1, 1)]),
        (3, [3, 1, 2], [('query', 3, 1), ('query', 3, 2), ('query', 3, 3)]),
        (3, [5, 5, 5], [('chmin', 1, 2, 2), ('query', 3, 1), ('query', 3, 2), ('query', 3, 3)]),
        (4, [2, 2, 2, 2], [('query', 4, 2)]),
        (2, [10**9, 0], [('chmin', 1, 2, 10**9), ('query', 2, 1)]),
        (2, [-5, 3], [('chmin', 1, 2, -10), ('query', 2, 1)]),
        (5, [9, 8, 7, 6, 5], [('chmin', 2, 4, 0), ('query', 5, 1), ('query', 5, 5)]),
        (2, [1, 2], [('chmin', 2, 2, 100), ('query', 2, 2)]),
        (6, [5, 4, 3, 2, 1, 0], [('chmin', 1, 6, 10), ('query', 6, 6)]),
        (3, [0, 0, 0], [('chmin', 1, 3, 0), ('query', 3, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        a = [rng.randint(-3, 3) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if n == 0:
                break
            if rng.random() < 0.5:
                l = rng.randint(1, n)
                r = rng.randint(l, n)
                x = rng.randint(-3, 3)
                ops.append(('chmin', l, r, x))
            else:
                p = rng.randint(1, n)
                k = rng.randint(1, p)
                ops.append(('query', p, k))
        cases.append((n, a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        q = 150000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        ops = []
        for i in range(q):
            if i % 2 == 0:
                l = rng.randint(1, n)
                r = rng.randint(l, n)
                x = rng.randint(-10**9, 10**9)
                ops.append(('chmin', l, r, x))
            else:
                p = rng.randint(1, n)
                k = rng.randint(1, p)
                ops.append(('query', p, k))
        cases.append((n, a, ops))
    return cases
