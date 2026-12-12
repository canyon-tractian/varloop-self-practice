import random

SPEC = '''
kth_pair_xor_window(a, W, k)

Given a list a of nonnegative integers and an integer window width W >= 2, consider every
length-W contiguous window a[i:i+W]. Inside each window, consider all unordered pairs of distinct
indices (p, q), p < q, and compute xor = a[p] ^ a[q]. Duplicates are counted separately.

Return a list with one entry for each window, in left-to-right order. The entry is the kth largest
xor value among those pair xors, where k = 1 means the largest value. If len(a) < W, return [].
k must satisfy 1 <= k <= W*(W-1)//2; otherwise raise ValueError.

Input limits: len(a) <= 2000, 2 <= W <= 160, 0 <= a[i] < 2**20, and k is valid.
A correct solution must handle the largest inputs in about one second.

Worked example:
a = [1, 2, 3, 4], W = 3, k = 2
Windows: [1,2,3] and [2,3,4]
Pair xors: [1^2, 1^3, 2^3] = [3, 2, 1], so k=2 gives 2
Pair xors: [2^3, 2^4, 3^4] = [1, 6, 7], so k=2 gives 6
Return [2, 6]
'''

ENTRY = "kth_pair_xor_window"


def brute(a, W, k):
    if W < 2:
        raise ValueError("W must be at least 2")
    if len(a) < W:
        return []
    max_pairs = W * (W - 1) // 2
    if not (1 <= k <= max_pairs):
        raise ValueError("k is out of range")
    out = []
    for start in range(0, len(a) - W + 1):
        vals = []
        end = start + W
        for i in range(start, end - 1):
            ai = a[i]
            for j in range(i + 1, end):
                vals.append(ai ^ a[j])
        vals.sort(reverse=True)
        out.append(vals[k - 1])
    return out


def gen_small(rng):
    tuples = [
        ([], 2, 1),
        ([5], 2, 1),
        ([1, 2], 2, 1),
        ([1, 1], 2, 1),
        ([1, 2, 3], 3, 1),
        ([1, 2, 3], 3, 2),
        ([1, 2, 3], 3, 3),
        ([1, 2, 3, 4], 3, 2),
        ([0, 0, 0, 0], 4, 6),
        ([7, 7, 7], 3, 3),
        ([15, 0, 15, 0], 4, 1),
        ([2 ** 20 - 1, 0, 2 ** 20 - 1], 3, 3),
        ([5, 5, 5, 5], 4, 6),
        ([1, 2, 4, 8], 4, 1),
        ([1, 2, 4, 8], 4, 2),
        ([1, 2, 4, 8], 4, 3),
        ([1, 2, 4, 8], 4, 4),
        ([1, 2, 4, 8], 4, 5),
        ([1, 2, 4, 8], 4, 6),
        ([3, 6, 5, 7], 4, 6),
        ([9, 3, 9, 3, 9], 5, 10),
        ([2, 3, 5, 7, 11], 5, 1),
    ]
    for _ in range(14):
        n = rng.randint(0, 6)
        W = rng.randint(2, 5)
        if W <= n:
            k = rng.randint(1, W * (W - 1) // 2)
        else:
            k = 1
        a = [rng.randint(0, 15) for _ in range(n)]
        tuples.append((a, W, k))
    return tuples


def gen_large(rng):
    n = 2000
    W = 160
    max_pairs = W * (W - 1) // 2
    out = []
    for k in (1, max_pairs // 2, max_pairs):
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        out.append((a, W, k))
    return out
