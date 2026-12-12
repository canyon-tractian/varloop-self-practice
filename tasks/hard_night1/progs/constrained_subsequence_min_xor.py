import random

SPEC = '''
constrained_subsequence_min_xor(a, designated, parity)

Find the minimum XOR of the elements of any nonempty contiguous subsequence of a whose length has the requested parity and that contains at least one element whose value is in designated.

Parameters:
- a: list of n integers, 0 <= n <= 100000, 0 <= a[i] < 2^20.
- designated: list of distinct integers, size at most 8, each in [0, 2^20). It is a set of values.
- parity: 0 for even length, 1 for odd length.

Return: the minimum XOR (bitwise xor of the subsequence elements) over all valid subsequences. Return None if no valid subsequence exists.

Rules: the subsequence is contiguous and nonempty; its length parity means len(subsequence) % 2 == parity; it is valid iff at least one element's value appears in designated. The XOR is over the subsequence elements only.

Limits: n up to 100000; designated size up to 8; values < 2^20; parity in {0, 1}. A correct solution must process the largest inputs in about one second.

Worked example: constrained_subsequence_min_xor([3, 1, 2, 3], [2], 0) returns 1. The even-length subsequence [2, 3] (indices 2 through 3) contains a designated value and has xor 2 ^ 3 = 1; no valid even-length subsequence has smaller xor.
'''

ENTRY = "constrained_subsequence_min_xor"


def brute(a, designated, parity):
    d = set(designated)
    n = len(a)
    best = None
    for l in range(n):
        cur = 0
        seen = False
        for r in range(l, n):
            cur ^= a[r]
            if a[r] in d:
                seen = True
            length = r - l + 1
            if seen and length % 2 == parity:
                if best is None or cur < best:
                    best = cur
    return best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [1, 2], 1),
        ([0], [0], 1),
        ([0], [0], 0),
        ([1], [2], 1),
        ([1], [1], 1),
        ([1], [1], 0),
        ([5, 5], [5], 0),
        ([5, 5], [5], 1),
        ([5, 5], [6], 1),
        ([1, 2, 3], [3], 1),
        ([1, 2, 3], [3], 0),
        ([8, 4, 2, 1], [4], 0),
        ([8, 4, 2, 1], [4], 1),
        ([15, 15, 15, 15], [15], 0),
        ([15, 15, 15, 15], [15], 1),
        ([255, 255, 255], [255], 0),
        ([255, 255, 255], [255], 1),
        ([0, 0, 0, 0, 0], [0], 0),
        ([0, 0, 0, 0, 0], [0], 1),
        ([3, 1, 2, 3], [2], 0),
        ([3, 1, 2, 3], [2], 1),
        ([9, 9, 9, 9, 9], [9], 1),
        ([9, 9, 9, 9, 9], [9], 0),
        ([1, 2, 3, 4, 5], [2, 4], 0),
        ([1, 2, 3, 4, 5], [2, 4], 1),
        ([10, 20, 30, 40], [30], 0),
        ([10, 20, 30, 40], [30], 1),
        ([7, 8, 9, 10, 11, 12], [8, 10, 12], 0),
        ([7, 8, 9, 10, 11, 12], [8, 10, 12], 1),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        dsize = rng.randint(0, 3)
        designated = rng.sample(list(range(0, 16)), dsize)
        parity = rng.randint(0, 1)
        cases.append((a, designated, parity))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        unique = list(dict.fromkeys(a))
        dsize = min(5, len(unique))
        designated = rng.sample(unique, dsize)
        parity = rng.randint(0, 1)
        cases.append((a, designated, parity))
    return cases
