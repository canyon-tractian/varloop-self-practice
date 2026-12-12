import itertools

SPEC = '''
minimum_imbalance_for_prefix_xor_balanced_blocks(a, k, t)

Given a list `a` of n nonnegative integers, a nonnegative integer `k`, and a nonnegative integer `t`, partition the sequence into exactly `k` nonempty consecutive blocks.

Let `p[0] = 0` and `p[i] = a[0] ^ a[1] ^ ... ^ a[i-1]` for `1 <= i <= n`. For a block covering indices `l` through `r-1` (0-based, `0 <= l < r <= n`), its XOR is `p[r] ^ p[l]`.

The imbalance of a partition is the sum over all blocks of `(block_xor - t) ** 2`.

Return the minimum possible imbalance over all partitions of `a` into exactly `k` nonempty consecutive blocks.

Rules:
- `a` contains n integers with `0 <= n <= 500`.
- `0 <= k <= 100` and `k <= n`.
- `0 <= t < 2**20`.
- Every element of `a` satisfies `0 <= a[i] < 2**20`.
- If `k == 0`, return `0` when `n == 0`, otherwise return `-1`.
- If `k < 0`, `k > n`, or `k > 100`, return `-1`.
- The solution must handle the largest sizes in about one second.

Worked example:
`minimum_imbalance_for_prefix_xor_balanced_blocks([1, 2, 3], 2, 0)` returns `2`.
The best partition is `[1]` and `[2, 3]`: block XORs are `1` and `1`, so the imbalance is `(1 - 0) ** 2 + (1 - 0) ** 2 = 2`.
'''

ENTRY = "minimum_imbalance_for_prefix_xor_balanced_blocks"


def brute(a, k, t):
    n = len(a)
    if k == 0:
        return 0 if n == 0 else -1
    if k < 0 or k > n or k > 100:
        return -1

    pref = [0] * (n + 1)
    for i, x in enumerate(a, start=1):
        pref[i] = pref[i - 1] ^ x

    best = None
    for cuts in itertools.combinations(range(1, n), k - 1):
        prev = 0
        total = 0
        for c in cuts:
            block_xor = pref[c] ^ pref[prev]
            total += (block_xor - t) ** 2
            prev = c
        block_xor = pref[n] ^ pref[prev]
        total += (block_xor - t) ** 2
        if best is None or total < best:
            best = total
    return best


def gen_small(rng):
    cases = [
        ([], 0, 0),
        ([5], 1, 0),
        ([5], 1, 5),
        ([5], 1, 7),
        ([0, 0, 0], 3, 0),
        ([0, 0, 0], 1, 0),
        ([1, 2, 3], 2, 0),
        ([1, 2, 3], 2, 1),
        ([7, 7, 7, 7], 2, 7),
        ([15, 0, 15, 0], 2, 15),
        ([8, 4, 2, 1], 4, 0),
        ([8, 4, 2, 1], 1, 15),
        ([3, 6, 9, 12], 3, 5),
        ([255, 255, 255], 2, 0),
        ([255, 255, 255], 3, 255),
        ([10, 20, 30, 40, 50], 2, 0),
        ([10, 20, 30, 40, 50], 5, 0),
        ([1, 1, 1, 1, 1, 1], 3, 1),
        ([2, 3, 1, 2, 3, 1], 2, 0),
        ([9, 9, 9, 9, 9], 4, 9),
        ([1, 2, 4, 8, 16], 5, 0),
        ([1, 2, 4, 8, 16], 2, 0),
        ([5, 5, 5, 5], 2, 5),
        ([6, 3, 5, 1], 3, 2),
        ([0, 1, 0, 1, 0], 3, 1),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(1, n)
        t = rng.randint(0, 15)
        cases.append((a, k, t))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 500
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        k = 100
        t = rng.randint(0, 2 ** 20 - 1)
        cases.append((a, k, t))
    return cases
