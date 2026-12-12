SPEC = r'''
window_majority_lex_tiebreak_count(a, w, threshold)

Given a list `a` of n integers, a window size `w`, and an integer `threshold`, return the number of contiguous windows of length `w` in `a` that satisfy the following rule.

For each start index `i` from 0 to `n - w` inclusive, let `b = a[i:i+w]`. For every value `x` in `b`, let `freq(x)` be its count in `b`, and let `max_freq` be the largest frequency among values in `b`. Let `valid` be the set of values `x` in `b` such that `freq(x) >= threshold`. If `valid` is empty, the window does not count. Otherwise let `v` be the lexicographically smallest value in `valid` (for integers, the numerically smallest value). The window counts exactly when `freq(v) == max_freq`. Return the total number of windows that count.

Rules:
- `n >= 0`; `w >= 1`; `1 <= threshold <= w`; if `n < w`, return 0.
- Integer values are signed 32-bit integers.
- The answer is a nonnegative integer.
- Input size limits: `n <= 200000`, `1 <= w <= n` when `n >= w`, `1 <= threshold <= w`. A solution must process the largest inputs in about one second.

Worked example:
`window_majority_lex_tiebreak_count([1, 1, 2, 2, 2, 3], 5, 2)` returns `1`.
The first window `[1, 1, 2, 2, 2]` has frequencies `{1: 2, 2: 3}`; the smallest valid value is `1`, but `freq(1) = 2 != max_freq = 3`, so it does not count. The second window `[1, 2, 2, 2, 3]` has frequencies `{1: 1, 2: 3, 3: 1}`; the smallest valid value is `2`, and `freq(2) = 3 == max_freq`, so it counts. Total: `1`.
'''

ENTRY = "window_majority_lex_tiebreak_count"

def brute(a, w, threshold):
    n = len(a)
    if n < w:
        return 0
    total = 0
    for i in range(0, n - w + 1):
        b = a[i:i + w]
        freq = {}
        for x in b:
            freq[x] = freq.get(x, 0) + 1
        max_freq = max(freq.values())
        valid = [x for x, c in freq.items() if c >= threshold]
        if not valid:
            continue
        v = min(valid)
        if freq[v] == max_freq:
            total += 1
    return total

def gen_small(rng):
    fixed = [
        ([], 1, 1),
        ([7], 1, 1),
        ([7], 2, 1),
        ([5, 5], 2, 2),
        ([5, 5], 2, 1),
        ([1, 2], 2, 1),
        ([2, 1], 2, 1),
        ([1, 1, 2], 2, 2),
        ([1, 1, 2, 2], 2, 2),
        ([1, 2, 1, 2], 2, 1),
        ([1, 1, 2, 2, 2], 5, 2),
        ([1, 1, 2, 2, 2, 3], 5, 2),
        ([9, 9, 9, 9], 4, 3),
        ([9, 9, 9, 9], 4, 4),
        ([-5, -5, 3], 2, 2),
        ([-5, 3, -5], 2, 2),
        ([-100, -100, -100, -100], 3, 2),
        ([10, 20, 30, 40], 2, 2),
        ([4, 4, 4, 5, 5], 3, 2),
        ([1, 2, 3, 4, 5], 5, 3),
        ([2, 2, 1, 1], 4, 2),
        ([2, 2, 1, 1, 1], 5, 3),
        ([2, 2, 1, 1, 1], 5, 2),
        ([2, 2, 2, 1, 1], 5, 2),
        ([2, 2, 2, 1, 1], 5, 3),
        ([3, 3, 3, 3, 3, 3], 6, 6),
        ([-10 ** 9, -10 ** 9, 10 ** 9], 2, 2),
        ([10 ** 9, 10 ** 9, -10 ** 9], 2, 2),
    ]
    random_cases = []
    for _ in range(12):
        n = rng.randint(0, 7)
        w = 1 if n == 0 else rng.randint(1, n)
        a = [rng.randint(-3, 3) for _ in range(n)]
        threshold = rng.randint(1, w)
        random_cases.append((a, w, threshold))
    return fixed + random_cases

def gen_large(rng):
    cases = []
    for w, threshold in ((1000, 500), (2000, 1000), (500, 250)):
        n = 200000
        a = [rng.randint(0, 1) for _ in range(n)]
        cases.append((a, w, threshold))
    return cases
