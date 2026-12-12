import random

SPEC = '''
sliding_window_xor_rank_lazy_fenwick(a, k, q)

Given a list `a` of nonnegative integers, an integer window size `k`, and an integer target xor value `q`, process every contiguous window `a[i:i+k]` for `i = 0 .. n-k`, where `n = len(a)`.

For each window, compute the multiset `P` of adjacent xor values:
    P = { a[j] XOR a[j+1] for j = i, i+1, ..., i+k-2 }.

Let `cnt(v)` be the number of times xor value `v` occurs in `P`.
Define the rank of `q` in the window as follows:
    - If `q` does not occur in `P`, the rank is 0.
    - Otherwise, consider the distinct xor values present in `P`, sorted by `(cnt(v), v)` ascending. The rank is the 1-based position of `q` in that sorted order. Ties in count are broken by smaller xor value first.

Return a list of ranks, one for each window, in increasing `i` order.
If `a` is empty, return []. If `k == 1`, every window has empty `P`, so return a list of zeros of length `n`.

Limits: `0 <= n <= 100000`, `1 <= k <= n` for nonempty `a`, and all xor values are nonnegative integers below `2**20`. A solution must handle the largest sizes in about a second.

Worked example:
    a = [1, 2, 3], k = 2, q = 1
    window 0: P = {1 XOR 2 = 3}; q=1 is absent -> rank 0
    window 1: P = {2 XOR 3 = 1}; q=1 is present with count 1 -> rank 1
    return [0, 1]
'''

ENTRY = "sliding_window_xor_rank_lazy_fenwick"

def brute(a, k, q):
    n = len(a)
    if n == 0:
        return []
    if k < 1 or k > n:
        raise ValueError("invalid k")
    out = []
    for i in range(0, n - k + 1):
        p = [a[j] ^ a[j + 1] for j in range(i, i + k - 1)]
        counts = {}
        for v in p:
            counts[v] = counts.get(v, 0) + 1
        if q not in counts:
            out.append(0)
            continue
        items = sorted(((v, c) for v, c in counts.items()), key=lambda item: (item[1], item[0]))
        rank = 0
        for idx, (v, c) in enumerate(items, start=1):
            if v == q:
                rank = idx
                break
        out.append(rank)
    return out

def gen_small(rng):
    tuples = [
        ([], 1, 0),
        ([5], 1, 0),
        ([5], 1, 5),
        ([1, 2], 2, 3),
        ([1, 2], 2, 4),
        ([1, 2, 3], 2, 1),
        ([7, 7, 7], 3, 0),
        ([0, 1, 2, 3], 2, 3),
        ([5, 5, 5, 5], 4, 0),
        ([9, 9, 1], 2, 8),
        ([3, 1, 4, 1, 5], 3, 6),
        ([2, 3, 1, 2], 3, 1),
        ([4, 4, 4, 4, 4], 5, 0),
        ([1, 3, 2, 1], 2, 2),
        ([8, 4, 2, 1], 4, 15),
    ]
    for _ in range(20):
        n = rng.randint(1, 7)
        k = rng.randint(1, n)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(0, 7)
        tuples.append((a, k, q))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 100000
        k = 1000
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        q = rng.randint(0, 2 ** 20 - 1)
        tuples.append((a, k, q))
    return tuples
