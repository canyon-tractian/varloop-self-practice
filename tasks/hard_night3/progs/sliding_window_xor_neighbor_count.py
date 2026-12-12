import random

SPEC = '''
sliding_window_xor_neighbor_count(a, queries, x, bound)

Given a stream array `a` of nonnegative integers, a list of inclusive query windows `queries`, one nonnegative integer `x`, and a nonnegative integer `bound`, return a list of integers. For each query window `[l, r]`, the corresponding output value is the number of indices `i` with `l <= i <= r` such that the Hamming distance between `a[i]` and `x` is at most `bound`. Hamming distance is the number of positions where the binary representations of the two integers differ.

Signature:
    sliding_window_xor_neighbor_count(a, queries, x, bound)

Return value:
    A list of integers, one per query, in the same order as `queries`.

Rules:
    - `a` is a list of integers.
    - `queries` is a list of `[l, r]` or `(l, r)` pairs with `0 <= l <= r < len(a)`.
    - `x` is a nonnegative integer.
    - `bound` is a nonnegative integer.
    - All integers are ordinary Python integers; binary representations are compared by their bit patterns.
    - The solution must handle the largest sizes in about one second.

Input size limits:
    - `1 <= len(a) <= 200000`, or `a` may be empty with `queries == []`.
    - `0 <= len(queries) <= 20000`.
    - `0 <= a[i] < 2**20`.
    - `0 <= x < 2**20`.
    - `0 <= bound <= 2`.

Worked example:
    a = [1, 6, 3]
    queries = [(0, 2), (0, 1)]
    x = 5
    bound = 1
    returns [1, 1]

    Explanation: x = 5 = 0b101.
    a[0] = 1 = 0b001, xor = 0b100, Hamming distance 1.
    a[1] = 6 = 0b110, xor = 0b011, Hamming distance 2.
    a[2] = 3 = 0b011, xor = 0b110, Hamming distance 2.
    Window (0, 2) contains one qualifying element; window (0, 1) also contains one qualifying element.
'''

ENTRY = "sliding_window_xor_neighbor_count"


def brute(a, queries, x, bound):
    out = []
    for q in queries:
        l, r = q
        cnt = 0
        for i in range(l, r + 1):
            if bin(a[i] ^ x).count("1") <= bound:
                cnt += 1
        out.append(cnt)
    return out


def gen_small(rng):
    tuples = [
        ([], [], 0, 0),
        ([0], [(0, 0)], 0, 0),
        ([0], [(0, 0)], 0, 1),
        ([0], [(0, 0)], 1, 1),
        ([1], [(0, 0)], 1, 0),
        ([1], [(0, 0)], 1, 1),
        ([1], [(0, 0)], 2, 1),
        ([3], [(0, 0)], 3, 0),
        ([3], [(0, 0)], 3, 1),
        ([3], [(0, 0)], 5, 1),
        ([5], [(0, 0)], 5, 0),
        ([5], [(0, 0)], 5, 1),
        ([5], [(0, 0)], 6, 1),
        ([7], [(0, 0)], 7, 2),
        ([7], [(0, 0)], 7, 3),
        ([0, 0, 0], [(0, 2)], 0, 0),
        ([0, 1, 2], [(0, 2)], 0, 1),
        ([0, 1, 2], [(0, 1)], 0, 1),
        ([0, 1, 2], [(1, 2)], 1, 1),
        ([0, 2**20 - 1], [(0, 1)], 0, 20),
        ([0, 2**20 - 1], [(0, 1)], 2**20 - 1, 0),
        ([0, 2**20 - 1], [(0, 1)], 2**20 - 1, 1),
        ([5, 5, 5], [(0, 2)], 5, 0),
        ([5, 5, 6], [(0, 2)], 5, 1),
        ([1, 2, 4, 8], [(0, 3), (0, 1), (2, 3)], 0, 1),
    ]
    for _ in range(12):
        n = rng.randint(1, 8)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(1, 5)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        x = rng.randint(0, 15)
        bound = rng.randint(0, 2)
        tuples.append((a, queries, x, bound))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 2**20 - 1) for _ in range(n)]
        q = 20000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append((l, r))
        x = rng.randint(0, 2**20 - 1)
        bound = 2
        tuples.append((a, queries, x, bound))
    return tuples
