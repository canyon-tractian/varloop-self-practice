import random

SPEC = '''
Task: noncrossing_weighted_xor_matching

Signature:
    noncrossing_weighted_xor_matching(labels)

Return:
    An integer.

Rules:
    - labels is a list of nonnegative integers, each interpreted as a bit vector over GF(2).
    - Let n = len(labels).
    - If n is odd, return -1.
    - If n is even, choose a perfect matching of the points in their given order that is noncrossing and maximizes total weight.
    - The weight of pairing i < j is labels[i] XOR labels[j], interpreted as an integer.
    - Total weight is the sum of pair weights.
    - A matching is noncrossing iff no two pairs cross. For pairs (i, j) and (k, l) with i < j and k < l, they cross iff i < k < j < l or k < i < l < j.
    - Points are ordered on a line by their list positions.

Limits:
    - 0 <= n <= 260.
    - 0 <= labels[i] < 2^24.
    - The largest inputs must be handled in about one second.

Worked example:
    labels = [1, 2, 3, 0]
    The optimal noncrossing pairing is (0, 1) and (2, 3), with weight (1 XOR 2) + (3 XOR 0) = 3 + 3 = 6.
    Return 6.
'''

ENTRY = "noncrossing_weighted_xor_matching"


def brute(labels):
    n = len(labels)
    if n % 2:
        return -1
    if n == 0:
        return 0

    def crossing(p, q):
        i, j = p
        k, l = q
        return (i < k < j < l) or (k < i < l < j)

    def noncrossing(pairs):
        for a in range(len(pairs)):
            for b in range(a + 1, len(pairs)):
                if crossing(pairs[a], pairs[b]):
                    return False
        return True

    def rec(i, pairs):
        if i == n:
            if not noncrossing(pairs):
                return None
            return sum(labels[p[0]] ^ labels[p[1]] for p in pairs)
        best = None
        for j in range(i + 1, n):
            pairs.append((i, j))
            val = rec(i + 1, pairs)
            if val is not None:
                w = (labels[i] ^ labels[j]) + val
                if best is None or w > best:
                    best = w
            pairs.pop()
        return best

    return rec(0, [])


def gen_small(rng):
    tuples = [
        ([],),
        ([5],),
        ([0, 0],),
        ([1, 1],),
        ([1, 2],),
        ([0, 1, 2, 3],),
        ([3, 3, 3, 3],),
        ([7, 5, 2, 9],),
        ([0, 1, 1, 0],),
        ([4, 4, 1, 1],),
        ([2, 3, 1, 0],),
        ([8, 8, 8, 8],),
        ([1, 2, 3, 4],),
        ([5, 5, 6, 6],),
        ([9, 9, 9, 9],),
        ([0, 0, 1, 1],),
        ([2, 2, 2, 2],),
        ([1, 3, 5, 7],),
        ([10, 10, 10, 10],),
        ([3, 1, 4, 1],),
        ([6, 6, 6, 6],),
        ([2, 5, 8, 3],),
        ([0, 1, 2, 3, 4, 5],),
        ([1, 1, 2, 2, 3, 3],),
        ([4, 4, 4, 4, 4, 4],),
    ]
    for _ in range(12):
        n = rng.choice([2, 4, 6, 8])
        labels = [rng.randrange(0, 16) for _ in range(n)]
        tuples.append((labels,))
    return tuples


def gen_large(rng):
    n = 260
    random_labels = [rng.randrange(0, 1 << 24) for _ in range(n)]
    all_zero = [0] * n
    alternating = [0 if i % 2 == 0 else (1 << 23) - 1 for i in range(n)]
    return [(random_labels,), (all_zero,), (alternating,)]
