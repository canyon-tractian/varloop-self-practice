import random

SPEC = '''
sliding_xor_sort_rank_select(a, w, ops) -> list of int

Given a list a of n nonnegative integers, a window size w, and a list ops of operations, simulate the process and return the answers to every kth query, in query order.

Rules:
- 1 <= w <= n <= 100000.
- Every value in a is an integer in [0, 2^20 - 1].
- ops has length q <= 300.
- Each op is either:
  - ('set', i, x): set a[i] to x, where 0 <= i < n and 0 <= x < 2^20.
  - ('kth', k): ask for the kth smallest xor value among all length-w windows of the current array, with multiplicity. 1 <= k <= n - w + 1.
- A window xor is the xor of the w elements in that window.
- Return a list of ints, one answer per ('kth', k) op, in the order those ops appear.

Input size limits: n <= 100000, w <= 1000, q <= 300, values < 2^20. A correct solution must handle the largest inputs in about a second.

Worked example:
a = [1, 2, 3, 4], w = 2, ops = [('kth', 1), ('set', 0, 8), ('kth', 2)]
Initially the window xors are [1^2, 2^3, 3^4] = [3, 1, 7].
- ('kth', 1) -> 1
- set a[0] = 8, so the window xors become [8^2, 2^3, 3^4] = [10, 1, 7]
- ('kth', 2) -> 7
Return [1, 7].
'''

ENTRY = "sliding_xor_sort_rank_select"

def brute(a, w, ops):
    arr = list(a)
    answers = []
    for op in ops:
        if op[0] == 'set':
            arr[op[1]] = op[2]
        elif op[0] == 'kth':
            m = len(arr) - w + 1
            vals = []
            for s in range(m):
                x = 0
                for j in range(w):
                    x ^= arr[s + j]
                vals.append(x)
            vals.sort()
            answers.append(vals[op[1] - 1])
        else:
            raise ValueError("unknown op")
    return answers

def gen_small(rng):
    cases = [
        ([5], 1, [('kth', 1)]),
        ([1, 2, 3], 2, [('kth', 1), ('kth', 2)]),
        ([0, 0, 0, 0], 2, [('kth', 1), ('kth', 3)]),
        ([7, 7, 7], 3, [('kth', 1)]),
        ([0, 15, 0], 2, [('kth', 1), ('kth', 2)]),
        ([1, 2, 4, 8], 2, [('kth', 2)]),
        ([5, 5, 5, 5], 2, [('set', 0, 9), ('kth', 1), ('kth', 3)]),
        ([3, 1, 4, 1, 5], 3, [('kth', 2)]),
        ([(1 << 20) - 1, (1 << 20) - 1], 2, [('kth', 1)]),
        ([0, (1 << 20) - 1], 2, [('kth', 1)]),
        ([9, 9, 9, 9, 9], 4, [('kth', 1), ('kth', 2)]),
        ([1, 2, 3, 4, 5, 6], 3, [('set', 2, 0), ('kth', 1), ('kth', 4)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 7)
        w = rng.randint(1, n)
        a = [rng.randint(0, 7) for _ in range(n)]
        m = n - w + 1
        ops = []
        for _ in range(rng.randint(1, 6)):
            if rng.random() < 0.4:
                ops.append(('set', rng.randrange(n), rng.randint(0, 7)))
            else:
                ops.append(('kth', rng.randint(1, m)))
        cases.append((a, w, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        w = 1000
        m = n - w + 1
        a = [rng.randrange(1 << 20) for _ in range(n)]
        ops = []
        for i in range(300):
            if i % 2 == 0:
                ops.append(('set', rng.randrange(n), rng.randrange(1 << 20)))
            else:
                ops.append(('kth', rng.randint(1, m)))
        cases.append((a, w, ops))
    return cases
