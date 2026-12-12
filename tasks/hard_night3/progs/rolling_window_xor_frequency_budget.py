SPEC = '''
rolling_window_xor_frequency_budget(a, w, t, target, max_duplicates)

Given a list `a` of n nonnegative integers, consider every contiguous window of length `w` in `a`. If `w` is not positive or `w > n`, return 0.

For each window:
- compute `window_xor`, the bitwise XOR of its elements;
- compute `distinct`, the number of distinct values in the window;
- compute `duplicate_count = w - distinct`, the number of occurrences beyond the first occurrence of each distinct value.

A window is valid iff:
- `distinct >= t`;
- `window_xor == target`;
- `duplicate_count <= max_duplicates`.

Return the number of valid windows as an integer.

Input limits: 0 <= n <= 400000, 1 <= w <= 2000, 1 <= t <= w, 0 <= max_duplicates <= w - 1, and all values are nonnegative integers. The solution must handle the largest inputs in about one second.

Worked example:
rolling_window_xor_frequency_budget([1, 2, 3, 1, 2], 2, 2, 3, 0)
returns 2, because the windows [1, 2] and [1, 2] at the end have xor 3, distinct count 2, and duplicate count 0.
'''

ENTRY = "rolling_window_xor_frequency_budget"

def brute(a, w, t, target, max_duplicates):
    n = len(a)
    if w <= 0 or w > n:
        return 0
    count = 0
    for i in range(0, n - w + 1):
        window = a[i:i + w]
        window_xor = 0
        for value in window:
            window_xor ^= value
        distinct = len(set(window))
        duplicate_count = w - distinct
        if distinct >= t and window_xor == target and duplicate_count <= max_duplicates:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 1, 1, 0, 0),
        ([5], 1, 1, 5, 0),
        ([5], 2, 1, 0, 0),
        ([1, 2, 3], 2, 2, 3, 0),
        ([1, 2, 3, 1, 2], 2, 2, 3, 0),
        ([7, 7, 7, 7], 2, 1, 0, 3),
        ([7, 7, 7, 7], 2, 2, 0, 0),
        ([1, 2, 1, 2, 1, 2], 3, 2, 3, 1),
        ([9, 9, 9, 9, 9], 5, 1, 9, 4),
        ([4, 5, 6, 7], 4, 4, 2, 0),
        ([1, 1, 2, 2, 3, 3], 3, 2, 0, 1),
        ([0, 0, 0, 0], 2, 1, 0, 1),
        ([8, 8, 8], 3, 1, 8, 2),
        ([2, 4, 6, 8], 2, 2, 6, 0),
        ([3, 3, 4, 4, 5, 5], 2, 2, 7, 0),
        ([10, 20, 30, 40], 2, 2, 30, 0),
        ([1, 2, 3, 4, 5], 3, 3, 0, 0),
        ([1, 2, 3, 4, 5], 3, 3, 1, 0),
        ([1, 2, 3, 4, 5], 3, 2, 0, 2),
        ([5, 5, 5, 6, 6], 4, 2, 3, 2),
        ([1, 2, 3, 4, 5, 6], 4, 3, 0, 1),
        ([1, 2, 3, 4, 5, 6], 4, 4, 0, 0),
        ([1, 2, 3, 4, 5, 6], 4, 3, 1, 1),
        ([2, 2, 2, 2, 2, 2], 3, 1, 2, 2),
        ([1, 1, 2, 2, 3, 3, 4, 4], 4, 2, 0, 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        w = rng.randint(1, n) if n > 0 else 1
        a = [rng.randint(0, 5) for _ in range(n)]
        t = rng.randint(1, w)
        target = rng.randint(0, 15)
        max_duplicates = rng.randint(0, w - 1)
        cases.append((a, w, t, target, max_duplicates))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 400000
        w = 2000
        a = [rng.randint(0, 1000000) for _ in range(n)]
        t = rng.randint(20, 100)
        target = rng.randint(0, 2 ** 31 - 1)
        max_duplicates = rng.randint(0, 50)
        cases.append((a, w, t, target, max_duplicates))
    return cases
