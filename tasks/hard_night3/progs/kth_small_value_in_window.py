import random

SPEC = '''
kth_small_value_in_window(arr, window, k, queries)

You are given a dynamic array `arr` of integers, a fixed window length `window`, a 1-based rank `k`, and a list of valid left-window indices `queries`.

For each query `l` in `queries`, consider the contiguous window `arr[l:l + window]`. Return the `k`th smallest value in that window, where values are sorted ascending and `k = 1` means the minimum.

Return a list of integers, one answer per query, in the same order as `queries`.

Rules:
- `arr` is a list of `n` integers.
- `1 <= window <= n`.
- `1 <= k <= window`.
- Every query is a valid left index `l` with `0 <= l <= n - window`.
- Values may be negative and may contain ties.
- Input size limits: `n` up to 100000, `window` up to 50000, `len(queries)` up to 100000, and `k` up to `window`.
- The solution must handle the largest sizes in about a second.

Worked example:
`arr = [5, 1, 9, 3, 7]`, `window = 3`, `k = 2`, `queries = [0, 1, 2]`.
- Window at 0: `[5, 1, 9]`, sorted `[1, 5, 9]`, 2nd smallest is `5`.
- Window at 1: `[1, 9, 3]`, sorted `[1, 3, 9]`, 2nd smallest is `3`.
- Window at 2: `[9, 3, 7]`, sorted `[3, 7, 9]`, 2nd smallest is `7`.
Return `[5, 3, 7]`.
'''

ENTRY = "kth_small_value_in_window"

def brute(arr, window, k, queries):
    answers = []
    for left in queries:
        window_values = arr[left:left + window]
        answers.append(sorted(window_values)[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([7], 1, 1, [0]),
        ([2, 2, 2], 3, 2, [0]),
        ([10**9, -10**9, 0], 3, 2, [0]),
        ([4, 1, 4, 1], 2, 1, [0, 1, 2]),
        ([4, 1, 4, 1], 2, 2, [0, 1, 2]),
        ([9, 8, 7, 6, 5], 5, 5, [0]),
        ([9, 8, 7, 6, 5], 5, 1, [0]),
        ([3, 3, 1, 1, 2], 4, 3, [0, 1]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 6)
        window = rng.randint(1, n)
        k = rng.randint(1, window)
        arr = [rng.randint(-5, 5) for _ in range(n)]
        queries = [rng.randint(0, n - window) for _ in range(rng.randint(1, 3))]
        cases.append((arr, window, k, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        window = 50000
        k = rng.randint(1, window)
        arr = [rng.randint(-10**9, 10**9) for _ in range(n)]
        queries = [rng.randint(0, n - window) for _ in range(100000)]
        cases.append((arr, window, k, queries))
    return cases
