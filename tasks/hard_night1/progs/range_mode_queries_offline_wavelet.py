SPEC = '''
Given a static integer array `a` and many range-mode queries, answer all queries.

Function signature:

range_mode_queries_offline_wavelet(a, queries)

Arguments:
- `a`: a list of integers, length `n`.
- `queries`: a list of `[l, r]` pairs, where `0 <= l <= r < n`. Indices are 0-based and inclusive.

Return value:
- A list of integers, one per query, in the same order as `queries`.
- For query `[l, r]`, return the mode of subarray `a[l:r+1]`: the value with the highest frequency in that subarray.
- If several values have the same highest frequency, return the smallest such value.
- If `n == 0`, then `queries` is empty and the return value is `[]`.

Input size limits:
- `0 <= n <= 50000`
- `0 <= len(queries) <= 50000`
- `0 <= a[i] <= 1000000`
- All query indices are valid.
- The solution must handle the largest sizes in about one second.

Worked example:
Input:
a = [2, 1, 2, 3, 2, 1]
queries = [[0, 5], [0, 2], [3, 5], [1, 1]]

Output:
[2, 2, 1, 1]

Explanation:
- `a[0:6]` has counts `{2: 3, 1: 2, 3: 1}`, so the mode is `2`.
- `a[0:3]` has counts `{2: 2, 1: 1}`, so the mode is `2`.
- `a[3:6]` has counts `{3: 1, 2: 1, 1: 1}`; the smallest tied mode is `1`.
- `a[1:2]` has counts `{1: 1}`, so the mode is `1`.
'''

ENTRY = "range_mode_queries_offline_wavelet"

def brute(a, queries):
    from collections import Counter
    out = []
    n = len(a)
    for q in queries:
        l, r = q
        counts = Counter(a[l:r + 1])
        best = max(counts.values())
        out.append(min(value for value, count in counts.items() if count == best))
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [[0, 0]]),
        ([7], [[0, 0], [0, 0]]),
        ([1, 2], [[0, 1]]),
        ([2, 1], [[0, 1]]),
        ([3, 3, 1, 1], [[0, 3]]),
        ([9, 9, 9, 1, 1], [[0, 4]]),
        ([0, 0, 0, 0], [[0, 3]]),
        ([1000000000, 1000000000, 0], [[0, 2]]),
        ([0, 1000000000, 0], [[0, 2]]),
        ([5, 5, 5, 5, 5], [[0, 4]]),
        ([4, 4, 2, 2, 2], [[0, 4]]),
        ([8, 1, 8, 2, 8, 3], [[0, 5]]),
        ([1, 2, 3, 4, 5], [[0, 4]]),
        ([2, 2, 1, 1, 3, 3], [[0, 5]]),
        ([6, 6, 6, 6, 6, 6, 6], [[0, 6]]),
        ([1, 1, 2, 2, 2, 3], [[0, 5]]),
        ([7, 7, 7, 7, 7, 7, 7, 7], [[0, 7]]),
        ([2, 1, 2, 1, 2, 1], [[0, 5]]),
        ([5, 5, 5, 5, 5, 5, 5, 5, 5, 5], [[0, 9]]),
    ]
    for _ in range(22):
        n = rng.randint(0, 14)
        a = [rng.randint(0, 6) for _ in range(n)]
        q = 0 if n == 0 else rng.randint(0, 10)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        a = [rng.randint(0, 1000000) for _ in range(n)]
        queries = []
        for _ in range(50000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((a, queries))
    return cases
