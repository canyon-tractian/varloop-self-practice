import itertools

SPEC = '''
overlap_xor_superstring_order(strings: list[str]) -> list[int]

Input: a list of binary strings, each string containing only '0' and '1'. The number of strings n satisfies 0 <= n <= 16, and every string has length 1 <= len(s) <= 8.

For two strings a and b, define overlap_len(a, b) as the largest integer k in [1, min(len(a), len(b))] such that the suffix of a of length k equals the prefix of b of length k. If no such k exists, overlap_len(a, b) = 0. A pair (a, b) is overlap-compatible iff overlap_len(a, b) >= 1.

Define xor_overhead(a, b) as follows: align a and b on the right by padding the shorter string on the left with '0' characters to length max(len(a), len(b)); XOR the two aligned binary strings bitwise; count the number of positions where the XOR bit is 1. For equal-length strings this is the Hamming distance.

For a permutation p of indices 0..n-1, check every adjacent pair (p[t], p[t+1]). If any adjacent pair is not overlap-compatible, the permutation is invalid. Otherwise the objective value of p is max over adjacent pairs of xor_overhead(strings[p[t]], strings[p[t+1]]); for n <= 1 the objective value is 0.

Return a list of indices giving an overlap-compatible order with minimal objective value. If several orders attain the minimal objective value, return the lexicographically smallest list of indices. If no permutation is overlap-compatible, return [].

The solution must handle the largest allowed inputs (n = 16, length 8) in about a second.

Worked example:
strings = ['01', '10', '11']
overlap_len('01', '10') = 1, overlap_len('10', '11') = 0, overlap_len('11', '01') = 0,
overlap_len('01', '11') = 1, overlap_len('10', '01') = 1, overlap_len('11', '10') = 1.
Valid orders include [0, 2, 1], [1, 0, 2], and [2, 1, 0].
xor_overhead('01', '11') = 1, xor_overhead('11', '10') = 1, xor_overhead('10', '01') = 2.
Thus [0, 2, 1] has objective max(1, 1) = 1, while the other two have objective 2.
Return [0, 2, 1].
'''

ENTRY = "overlap_xor_superstring_order"

def brute(strings):
    def overlap_len(a, b):
        m = min(len(a), len(b))
        for k in range(m, 0, -1):
            if a[-k:] == b[:k]:
                return k
        return 0

    def xor_overhead(a, b):
        m = max(len(a), len(b))
        aa = a.rjust(m, '0')
        bb = b.rjust(m, '0')
        return sum(1 for x, y in zip(aa, bb) if x != y)

    n = len(strings)
    best_key = None
    best_perm = None
    for perm in itertools.permutations(range(n)):
        obj = 0
        ok = True
        for t in range(n - 1):
            a = strings[perm[t]]
            b = strings[perm[t + 1]]
            if overlap_len(a, b) == 0:
                ok = False
                break
            w = xor_overhead(a, b)
            if w > obj:
                obj = w
        if not ok:
            continue
        key = (obj, perm)
        if best_key is None or key < best_key:
            best_key = key
            best_perm = perm
    if best_perm is None:
        return []
    return list(best_perm)

def gen_small(rng):
    return [
        ([],),
        (['0'],),
        (['1'],),
        (['00'],),
        (['01', '10'],),
        (['0', '1'],),
        (['0', '0'],),
        (['1', '1'],),
        (['01', '01'],),
        (['01', '10', '11'],),
        (['01', '10', '01'],),
        (['00', '01', '10', '11'],),
        (['0', '01', '001'],),
        (['1', '11', '111'],),
        (['00', '11', '00', '11'],),
        (['01', '11', '01', '11'],),
        (['10', '01', '10', '01'],),
        (['0', '00', '000', '0000'],),
        (['1', '11', '111', '1111'],),
        (['01', '11', '01', '10'],),
        (['10', '11', '10', '01'],),
        (['00', '01', '00', '01'],),
        (['11', '10', '11', '10'],),
        (['0', '1', '0', '1'],),
        (['1', '0', '1', '0'],),
        (['01', '00', '10', '11'],),
        (['10', '00', '01', '11'],),
        (['00', '10', '01', '11'],),
        (['01', '10', '00', '11'],),
        (['11', '00', '01', '10'],),
    ]

def gen_large(rng):
    s1 = ['10101011'] * 16
    s2 = ['1' + ''.join(rng.choice('01') for _ in range(6)) + '1' for _ in range(16)]
    s3 = ['1' + ''.join(rng.choice('01') for _ in range(6)) + '1' for _ in range(16)]
    return [(s1,), (s2,), (s3,)]
