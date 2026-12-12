SPEC = '''
weighted_noncrossing_xor_matching(values)

Given a list of nonnegative integers `values`, find a noncrossing matching on the indices 0..len(values)-1 that maximizes the sum of edge weights.

Edge weight between indices i and j (i < j) is:
    xor_similarity(values[i], values[j]) =
        max(values[i].bit_length(), values[j].bit_length()) - popcount(values[i] ^ values[j])
where popcount(x) is the number of 1 bits in x.

A matching pairs disjoint indices. It is noncrossing iff no two chosen pairs (i, j) and (k, l) satisfy i < k < j < l. Nested pairs are allowed.

If len(values) is odd, exactly one index may be left unmatched. Otherwise all indices must be matched.

Return a tuple (total_weight, pairs), where pairs is a list of [i, j] with i < j, sorted by i. If several matchings achieve the maximum weight, return the lexicographically smallest list of pairs. For empty input or a single element, return (0, []).

Input limits: len(values) <= 180, each value is between 0 and 2**31 - 1. A correct solution must handle the largest inputs in about one second.

Worked example:
    values = [1, 2, 3, 4]
    returns (2, [[0, 3], [1, 2]])
'''

ENTRY = "weighted_noncrossing_xor_matching"


def _popcount(x):
    return bin(x).count("1")


def _xor_similarity(a, b):
    return max(a.bit_length(), b.bit_length()) - _popcount(a ^ b)


def brute(values):
    n = len(values)
    best = (-10 ** 18, None)
    used = [False] * n
    pairs = []

    def rec():
        nonlocal best
        i = 0
        while i < n and used[i]:
            i += 1
        if i == n:
            weight = sum(_xor_similarity(values[a], values[b]) for a, b in pairs)
            candidate = (weight, tuple(pairs))
            if candidate > best:
                best = candidate
            return
        if n % 2 == 1:
            used[i] = True
            rec()
            used[i] = False
        for j in range(i + 1, n):
            if used[j]:
                continue
            ok = True
            for a, b in pairs:
                if (i < a < j < b) or (a < i < b < j):
                    ok = False
                    break
            if not ok:
                continue
            used[i] = True
            used[j] = True
            pairs.append((i, j))
            rec()
            pairs.pop()
            used[i] = False
            used[j] = False

    rec()
    if best[1] is None:
        return (0, [])
    return (best[0], [list(p) for p in best[1]])


def gen_small(rng):
    data = [
        [],
        [5],
        [1, 2],
        [0, 0],
        [7, 7],
        [1, 2, 3],
        [1, 2, 3, 4],
        [0, 0, 0, 0],
        [2 ** 31 - 1, 2 ** 31 - 1],
        [0, 2 ** 31 - 1],
        [5, 5, 5, 5],
        [3, 6, 9, 12],
        [15, 10, 5, 0],
        [1, 2, 3, 4, 5],
        [8, 4, 2, 1],
        [6, 3, 12, 9],
        [2, 8, 4, 16],
        [9, 9, 9, 9, 9],
        [1, 4, 2, 8, 3, 16],
        [13, 7, 11, 5, 3, 1],
        [2 ** 31 - 1, 0, 2 ** 31 - 1, 0],
        [4, 4, 4, 4, 4, 4],
        [1, 8, 2, 16, 3, 32],
        [10, 20, 30, 40],
        [2, 4, 8, 16, 32, 64],
        [17, 5, 11, 13],
    ]
    return [(list(x),) for x in data]


def gen_large(rng):
    out = []
    for _ in range(3):
        values = [rng.randrange(0, 2 ** 31) for _ in range(180)]
        out.append((values,))
    return out
