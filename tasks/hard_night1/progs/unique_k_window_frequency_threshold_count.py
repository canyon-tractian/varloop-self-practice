SPEC = '''Task: unique_k_window_frequency_threshold_count(a, k)

Given a list `a` of `n` integers and an integer `k` with `1 <= k <= n`, consider every contiguous window `a[i:i + k]` for `i = 0, ..., n - k`.

For each window, let `threshold = k // 2`. Count the number of distinct values whose frequency inside that window is strictly greater than `threshold`.

Return a list of integers of length `n - k + 1`, where element `i` is the count for window `a[i:i + k]`.

Input size limits: `1 <= n <= 200000`, `1 <= k <= n`, and values are arbitrary integers with absolute value at most `10^9`. The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 2, 3, 2]`, `k = 3`
- `threshold = 3 // 2 = 1`
- Window `[1, 2, 2]`: frequencies are `{1: 1, 2: 2}`; only value `2` has frequency `> 1`, so count `1`.
- Window `[2, 2, 3]`: frequencies are `{2: 2, 3: 1}`; only value `2` has frequency `> 1`, so count `1`.
- Window `[2, 3, 2]`: frequencies are `{2: 2, 3: 1}`; only value `2` has frequency `> 1`, so count `1`.

Return `[1, 1, 1]`.'''

ENTRY = "unique_k_window_frequency_threshold_count"

def brute(a, k):
    n = len(a)
    threshold = k // 2
    out = []
    for i in range(0, n - k + 1):
        window = a[i:i + k]
        freq = {}
        for x in window:
            freq[x] = freq.get(x, 0) + 1
        out.append(sum(1 for c in freq.values() if c > threshold))
    return out

def gen_small(rng):
    cases = [
        ([5], 1),
        ([5, 5], 2),
        ([5, 5], 1),
        ([1, 2, 3], 3),
        ([1, 1, 2], 3),
        ([1, 1, 2, 2], 4),
        ([1, 1, 1, 2], 4),
        ([1, 2, 2, 3, 3], 5),
        ([1, 1, 1, 2, 3], 5),
        ([1, 2, 3, 4, 5], 5),
        ([7, 7, 7, 7, 7], 5),
        ([1, 1, 2, 2, 1, 1], 6),
        ([1, 1, 1, 1, 2, 2], 6),
        ([1, 2, 1, 2, 1, 2], 4),
        ([1, 1, 2, 2, 3, 3], 6),
        ([1, 1, 1, 2, 2, 2], 6),
        ([1, 1, 1, 1, 2, 2], 6),
        ([-5, -5, 3], 3),
        ([10 ** 9, 10 ** 9, 10 ** 9], 3),
        ([0, 0, 0, 0, 0, 0, 0], 7),
        ([1, 2, 1, 2, 1, 2, 1, 2], 4),
        ([1, 1, 2, 2, 1, 1, 2, 2], 4),
        ([1, 1, 1, 2, 2, 2, 1, 1], 5),
        ([2, 2, 2, 1, 1, 1, 2, 2], 6),
        ([2, 2, 2, 2, 1, 1], 6),
        ([1, 2, 3, 4, 5, 6], 3),
        ([9, 9, 9, 9, 9, 9, 9, 9], 8),
        ([1, 1, 2, 2, 3, 3, 4, 4], 8),
        ([1, 1, 1, 1, 2, 2, 2, 2], 8),
        ([1, 1, 1, 1, 1, 2, 2, 2], 8),
    ]
    for _ in range(12):
        n = rng.randint(1, 8)
        k = rng.randint(1, n)
        a = [rng.randint(-3, 3) for _ in range(n)]
        cases.append((a, k))
    return cases

def gen_large(rng):
    n = 200000
    k = 1000
    a1 = [7] * n
    a2 = []
    for _ in range(n):
        if rng.random() < 0.6:
            a2.append(5)
        else:
            a2.append(rng.randint(1, 10000))
    a3 = [9] * (n // 2) + [8] * (n - n // 2)
    return [(a1, k), (a2, k), (a3, k)]
