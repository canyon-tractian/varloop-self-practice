import random

SPEC = '''
xor_prefix_conflict_threshold_count(a, thresholds, forbidden)

Given a binary array `a` of length `n` (each element is 0 or 1), a list of nonnegative integer thresholds, and a list of nonnegative integer forbidden bitmasks, count subarray endpoints/subarrays whose computed mask does not belong to the forbidden set.

Definitions:
- Subarrays are nonempty: choose `0 <= l <= r < n`.
- For a subarray `[l, r]`, compute its mask as the xor of `(a[j] << j)` for `j` in `[l, r]`. Because the bits do not overlap, this equals the bitmask of positions `j` in `[l, r]` where `a[j] == 1`.
- For each threshold `t` in `thresholds`, count subarrays `[l, r]` such that `r - l + 1 <= t` and the subarray mask is not in `forbidden`.
- Return a list of integers, one count per threshold, in the same order as `thresholds`.

Rules:
- `0 <= n <= 5000`.
- `0 <= len(thresholds) <= 50`.
- `0 <= len(forbidden) <= 200`.
- Thresholds are nonnegative integers; if `t >= n`, every nonempty subarray is length-eligible.
- Forbidden values are nonnegative integers; only bits below `n` can ever appear in a subarray mask.
- The solution must handle the largest input sizes in about a second.

Worked example:
`a = [1, 0, 1, 1]`, `thresholds = [2, 4]`, `forbidden = [0, 5]`
returns `[6, 8]`.
'''

ENTRY = "xor_prefix_conflict_threshold_count"


def brute(a, thresholds, forbidden):
    forb = set(forbidden)
    n = len(a)
    counts = []
    for t in thresholds:
        count = 0
        for l in range(n):
            mask = 0
            for r in range(l, n):
                if a[r]:
                    mask ^= (1 << r)
                if r - l + 1 > t:
                    break
                if mask not in forb:
                    count += 1
        counts.append(count)
    return counts


def gen_small(rng):
    cases = [
        ([], [0, 1, 5], [0, 1, 3]),
        ([0], [0, 1, 10], [0, 1]),
        ([1], [0, 1, 10], [0, 1]),
        ([1, 1], [1, 2, 3], [0, 1, 2, 3]),
        ([0, 0, 0], [0, 1, 2, 3], [0]),
        ([1, 0, 1], [1, 2, 3], [5, 6, 7]),
        ([1, 0, 1, 1], [2, 4], [0, 5]),
        ([1, 1, 0, 1], [1, 1, 2], [0, 3, 7, 15]),
        ([0, 1, 0, 1, 0], [0, 2, 5], [2, 8, 10]),
        ([1, 1, 1, 1, 1], [0, 1, 5], [31, 0, 1]),
        ([0, 0, 0, 0, 0], [0, 1, 5], [0, 1, 31]),
        ([1, 0, 1, 0, 1, 0], [3, 6], [0, 0b101010, 0b111111]),
        ([1, 1, 1, 1, 1, 1], [2, 6], [0, 0b111111]),
        ([0, 1, 0, 1, 0, 1], [1, 2, 3, 4, 5, 6], [0, 0b010101, 0b101010]),
        ([1, 0, 0, 1, 0, 0], [2, 4, 6], [0, 0b100001, 0b111111]),
    ]
    for _ in range(25):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 1) for _ in range(n)]
        m = rng.randint(1, 3)
        thresholds = [rng.randint(0, n + 1) for _ in range(m)]
        if rng.random() < 0.3:
            thresholds[-1] = thresholds[0]
        k = rng.randint(0, 4)
        forb = []
        for _ in range(k):
            if rng.random() < 0.6:
                forb.append(rng.getrandbits(n) if n > 0 else 0)
            else:
                forb.append(rng.randint(0, 2 ** (n + 2)))
        cases.append((a, thresholds, forb))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        a = [1 if rng.random() < 0.5 else 0 for _ in range(n)]
        thresholds = [rng.randint(0, n) for _ in range(50)]
        thresholds[0] = 0
        thresholds[1] = n
        thresholds[2] = thresholds[0]
        forb = []
        for _ in range(60):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            mask = 0
            for j in range(l, r + 1):
                if a[j]:
                    mask ^= (1 << j)
            forb.append(mask)
        for _ in range(80):
            forb.append(rng.getrandbits(n))
        for _ in range(58):
            forb.append(rng.getrandbits(n + 5))
        forb.append(0)
        forb.append((1 << n) - 1)
        cases.append((a, thresholds, forb))
    return cases
