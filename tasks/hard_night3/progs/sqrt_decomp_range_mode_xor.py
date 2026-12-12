from collections import Counter

SPEC = '''
sqrt_decomp_range_mode_xor(n, a, ops)

You are given a dynamic array of length n and a sequence of operations.

Arguments:
- n: non-negative integer, length of a.
- a: list of n integers, each in [0, 10**9].
- ops: list of operation tuples. Each operation is either:
  - ('set', i, x): set a[i] to x, where 0 <= i < n and 0 <= x <= 10**9.
  - ('query', l, r): query the inclusive subarray a[l:r+1], where 0 <= l <= r < n.

Return value:
- A list containing one [mode, xor] pair for each ('query', l, r) operation, in the order the queries appear.
- mode is the value that occurs most frequently in a[l:r+1]. If several values have the same maximum frequency, return the smallest such value.
- xor is the bitwise XOR of the values in a[l:r+1].

Limits:
- 0 <= n <= 20000.
- 0 <= len(ops) <= 20000.
- All array values and set values are integers in [0, 10**9].
- The solution must handle the largest sizes in about a second.

Worked example:
sqrt_decomp_range_mode_xor(5, [1, 2, 2, 3, 2], [('query', 0, 4), ('set', 0, 9), ('query', 0, 4)])
returns [[2, 0], [2, 8]].
'''

ENTRY = "sqrt_decomp_range_mode_xor"

def brute(n, a, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == 'set':
            _, i, x = op
            arr[i] = x
        elif op[0] == 'query':
            _, l, r = op
            sub = arr[l:r + 1]
            freq = Counter(sub)
            max_freq = max(freq.values())
            mode = min(v for v, f in freq.items() if f == max_freq)
            x = 0
            for v in sub:
                x ^= v
            out.append([mode, x])
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [7], [('query', 0, 0)]),
        (2, [5, 5], [('query', 0, 1)]),
        (3, [4, 4, 9], [('query', 0, 2)]),
        (4, [1, 2, 3, 4], [('query', 0, 3)]),
        (5, [1, 2, 2, 3, 2], [('query', 0, 4), ('set', 0, 9), ('query', 0, 4)]),
        (5, [0, 0, 0, 0, 0], [('query', 0, 4)]),
        (5, [10**9, 10**9, 0, 10**9, 0], [('query', 0, 4)]),
        (6, [3, 1, 2, 3, 1, 2], [('query', 0, 5)]),
        (6, [9, 8, 7, 6, 5, 4], [('query', 0, 5)]),
        (7, [2, 2, 2, 2, 2, 2, 2], [('query', 0, 6)]),
        (8, [5, 5, 6, 6, 7, 7, 8, 8], [('query', 0, 7)]),
        (4, [1, 2, 2, 3], [('query', 0, 1), ('query', 1, 2), ('query', 0, 3)]),
        (5, [10, 20, 30, 40, 50], [('set', 2, 20), ('query', 0, 4)]),
        (5, [10, 20, 30, 40, 50], [('set', 0, 20), ('query', 0, 4)]),
        (3, [1, 2, 3], [('set', 1, 1), ('query', 0, 2)]),
        (4, [1, 1, 2, 2], [('query', 0, 3)]),
        (4, [2, 2, 1, 1], [('query', 0, 3)]),
        (5, [7, 7, 7, 8, 8], [('query', 0, 4)]),
        (5, [8, 8, 7, 7, 7], [('query', 0, 4)]),
        (6, [1, 2, 3, 4, 5, 6], [('query', 0, 5), ('set', 5, 1), ('query', 0, 5)]),
        (6, [1, 2, 3, 4, 5, 6], [('set', 0, 6), ('query', 0, 5)]),
        (2, [0, 10**9], [('query', 0, 1)]),
        (2, [10**9, 0], [('query', 0, 1)]),
        (3, [5, 5, 5], [('query', 0, 2), ('set', 0, 6), ('query', 0, 2)]),
    ]
    for _ in range(10):
        n = rng.randint(1, 7)
        a = [rng.randint(0, 20) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(1, 8)):
            if rng.random() < 0.4:
                ops.append(('set', rng.randrange(n), rng.randint(0, 20)))
            else:
                l = rng.randrange(n)
                r = rng.randrange(n)
                if l > r:
                    l, r = r, l
                ops.append(('query', l, r))
        cases.append((n, a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(0, 10**9) for _ in range(n)]
        ops = []
        for _ in range(20000):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randint(0, 10**9)))
            else:
                l = rng.randrange(n)
                r = rng.randrange(n)
                if l > r:
                    l, r = r, l
                ops.append(('query', l, r))
        cases.append((n, a, ops))
    return cases
