import random

SPEC = '''
Given a list a of n nonnegative integers, an integer bits B, and a list of queries, answer each query.

Function signature:
xor_median_selection_over_prefix_masks(a, queries, bits)

Return value:
A list of integers, one answer per query, in query order.

Definitions:
- 1 <= bits <= 24.
- 0 <= a[i] < 2^bits.
- Each query is a tuple (l, r, k) with 0 <= l < r <= n and 1 <= k <= bits.
- All query intervals are pairwise disjoint.
- For x in a[l:r], compute its k-bit prefix mask p(x) = x >> (bits - k), i.e. the most significant k bits of x, zero-extended.
- Consider all pairwise XORs p(x_i) XOR p(x_j) for i < j within the interval.
- Return the lower median of that multiset of XOR values: sort the values; if the count is odd, return the middle value; if it is even, return the lower of the two middle values.
- If an interval has length less than 2, return 0.

Input size limits:
- 0 <= n <= 200000.
- 1 <= len(queries) <= 10000.
- 1 <= bits <= 24.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [5, 3, 6]
queries = [(0, 3, 2)]
bits = 3
p(5) = 2, p(3) = 1, p(6) = 3.
Pairwise XORs are 2^1 = 3, 2^3 = 1, 1^3 = 2.
Sorted values are [1, 2, 3], so the lower median is 2.
Return [2].
'''

ENTRY = "xor_median_selection_over_prefix_masks"


def brute(a, queries, bits):
    answers = []
    for l, r, k in queries:
        projected = []
        for i in range(l, r):
            projected.append(a[i] >> (bits - k))
        values = []
        for i in range(len(projected)):
            for j in range(i + 1, len(projected)):
                values.append(projected[i] ^ projected[j])
        if not values:
            answers.append(0)
            continue
        values.sort()
        m = len(values)
        if m % 2 == 1:
            answers.append(values[m // 2])
        else:
            answers.append(values[m // 2 - 1])
    return answers


def gen_small(rng):
    fixed = [
        ([], [], 1),
        ([0], [(0, 1, 1)], 1),
        ([0], [(0, 1, 4)], 4),
        ([7], [(0, 1, 3)], 3),
        ([1, 1], [(0, 2, 1)], 1),
        ([1, 2], [(0, 2, 2)], 2),
        ([5, 3, 6], [(0, 3, 2)], 3),
        ([0, 0, 0, 0], [(0, 4, 2)], 2),
        ([3, 5, 6, 7], [(0, 4, 3)], 3),
        ([1, 1, 2, 2], [(0, 4, 2)], 2),
        ([4, 5, 6, 7], [(0, 2, 2), (2, 4, 2)], 3),
        ([2, 3], [(0, 1, 2), (1, 2, 2)], 2),
        ([8, 9], [(0, 2, 4)], 4),
        ([15, 0], [(0, 2, 4)], 4),
        ([6, 3], [(0, 2, 2)], 3),
        ([5, 5, 5], [(0, 3, 3)], 3),
        ([1, 2, 4, 8], [(0, 4, 4)], 4),
        ([7, 6, 5, 4], [(0, 4, 3)], 3),
    ]
    tuples = list(fixed)
    for _ in range(30):
        bits = rng.randint(1, 4)
        n = rng.randint(0, 6)
        a = [rng.getrandbits(bits) for _ in range(n)]
        intervals = []
        if n > 0:
            cut_count = rng.randint(0, n - 1)
            cuts = sorted(rng.sample(range(1, n), cut_count))
            start = 0
            for cut in cuts:
                intervals.append((start, cut))
                start = cut
            intervals.append((start, n))
        queries = [(l, r, rng.randint(1, bits)) for l, r in intervals]
        tuples.append((a, queries, bits))
    return tuples


def gen_large(rng):
    n = 200000
    bits = 24

    a1 = [rng.getrandbits(bits) for _ in range(n)]
    tuple1 = (a1, [(0, n, bits)], bits)

    a2 = [rng.getrandbits(bits) for _ in range(n)]
    tuple2 = (a2, [(0, 100000, 12), (100000, n, 12)], bits)

    a3 = [rng.getrandbits(bits) for _ in range(n)]
    queries3 = [(0, 190001, 24)]
    for i in range(9999):
        l = 190001 + i
        queries3.append((l, l + 1, 1))
    tuple3 = (a3, queries3, bits)

    return [tuple1, tuple2, tuple3]
