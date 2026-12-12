import random

SPEC = '''
window_kth_under_point_swaps(a, w, ops)

You are given an integer array `a` of length `n`, a window size `w`, and a list of operations.

Rules:
- `a` is a list of `n` integers. `0 <= n <= 30000`.
- If `n == 0`, then `w == 1` and `ops` is empty. Otherwise `1 <= w <= n`.
- `ops` is a list of length `m`, `0 <= m <= 30000`. Each operation is one of:
  - `('set', i, v)`: replace the current value at index `i` with integer `v`. `0 <= i < n`, `-1000000000 <= v <= 1000000000`.
  - `('query', r, k)`: consider the current sliding window ending at index `r`: `a[max(0, r - w + 1):r + 1]`. Let its size be `size = r + 1 - max(0, r - w + 1)`. `0 <= r < n`, and `1 <= k <= size`.
- Process operations in order. Point updates change the array for later operations.
- Return a list containing the answer to every `('query', r, k)` operation, in the order those operations appear. Each answer is the `k`th smallest value in the current window, using 1-based indexing.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
`a = [3, 1, 2, 4]`, `w = 2`, `ops = [('query', 1, 1), ('set', 0, 10), ('query', 1, 2), ('query', 3, 1)]`
Returns `[1, 10, 2]`.
'''

ENTRY = "window_kth_under_point_swaps"

def brute(a, w, ops):
    arr = list(a)
    n = len(arr)
    answers = []
    for op in ops:
        if op[0] == 'set':
            _, i, v = op
            arr[i] = v
        elif op[0] == 'query':
            _, r, k = op
            left = max(0, r - w + 1)
            right = min(n - 1, r)
            window = arr[left:right + 1]
            window.sort()
            answers.append(window[k - 1])
        else:
            raise ValueError('unknown operation')
    return answers

def gen_small(rng):
    cases = [
        ([], 1, []),
        ([5], 1, [('query', 0, 1)]),
        ([3, 1, 2], 2, [('query', 0, 1), ('query', 1, 1), ('query', 1, 2), ('query', 2, 1), ('query', 2, 2)]),
        ([2, 2, 2], 3, [('query', 2, 2)]),
        ([-1000000000, 1000000000, 0], 3, [('query', 2, 2)]),
        ([1, 2, 3], 2, [('set', 0, 100), ('query', 0, 1), ('query', 1, 1), ('query', 1, 2)]),
        ([1, 2, 3], 2, [('query', 1, 1), ('set', 1, 100), ('query', 1, 1), ('query', 1, 2)]),
        ([9, 8, 7], 1, [('query', 0, 1), ('query', 1, 1), ('query', 2, 1)]),
        ([4, 1, 3, 2], 4, [('query', 3, 2)]),
        ([5, 5, 1, 1, 9], 5, [('query', 4, 3)]),
        ([-5, -1, 0, 1, 5], 5, [('query', 4, 4)]),
        ([7], 1, [('set', 0, 8), ('query', 0, 1)]),
        ([1, 2], 2, [('set', 1, 1), ('query', 1, 1), ('query', 1, 2)]),
        ([3, 3, 1], 2, [('query', 2, 2), ('set', 2, 3), ('query', 2, 1), ('query', 2, 2)]),
        ([2, 1], 2, [('query', 0, 1), ('query', 1, 1), ('query', 1, 2)]),
    ]
    for _ in range(15):
        n = rng.randint(1, 6)
        w = rng.randint(1, n)
        m = rng.randint(1, 12)
        a = [rng.randint(-2, 3) for _ in range(n)]
        ops = []
        for _ in range(m):
            if rng.random() < 0.45:
                ops.append(('set', rng.randrange(n), rng.randint(-2, 3)))
            else:
                r = rng.randrange(n)
                size = r + 1 - max(0, r - w + 1)
                k = rng.randint(1, size)
                ops.append(('query', r, k))
        cases.append((a, w, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        w = 30000
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        m = 30000
        ops = []
        for _ in range(m):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randint(-1000000000, 1000000000)))
            else:
                r = rng.randrange(n)
                size = r + 1 - max(0, r - w + 1)
                k = rng.randint(1, size)
                ops.append(('query', r, k))
        cases.append((a, w, ops))
    return cases
