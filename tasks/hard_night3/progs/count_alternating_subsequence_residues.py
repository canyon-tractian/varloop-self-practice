import itertools

SPEC = '''
count_alternating_subsequence_residues(a, m, r)

You are given a circular integer array a of length n. A subsequence is produced by choosing a start index s in {0,...,n-1}, then moving forward along the circle (indices s, s+1 mod n, ..., s+n-1 mod n), and selecting at least three elements in that cyclic order. The selected elements form a sequence b_0,...,b_k (k >= 2). The sequence strictly alternates rise and fall if every consecutive difference b_{j+1}-b_j is nonzero and the signs of these differences alternate: either all differences are +,-,+,-,... or all are -,+,-,+,... . The subsequence hits the prescribed residue if at least one selected value b_j satisfies b_j == r (mod m), where r is in {0,...,m-1}.

Return the number of such subsequences over all choices of start index s and selected elements.

Input limits: 0 <= n <= 300, 1 <= m <= 64, 0 <= r < m, -10^9 <= a_i <= 10^9. The solution must handle the largest sizes in about a second.

Worked example: a=[1,3,2], m=5, r=2. Start 0 gives (1,3,2): differences +2,-1, alternates, and hits residue 2, so count 1. Start 1 gives (3,2,1): differences -1,-1, not alternating, so count 0. Start 2 gives (2,1,3): differences -1,+2, alternates, and hits residue 2, so count 1. Total 2.
'''

ENTRY = "count_alternating_subsequence_residues"

def brute(a, m, r):
    n = len(a)
    total = 0
    for s in range(n):
        rot = [a[(s + i) % n] for i in range(n)]
        for length in range(3, n + 1):
            for idxs in itertools.combinations(range(n), length):
                seq = [rot[i] for i in idxs]
                diffs = [seq[j + 1] - seq[j] for j in range(len(seq) - 1)]
                if any(d == 0 for d in diffs):
                    continue
                signs = [1 if d > 0 else -1 for d in diffs]
                if any(signs[j + 1] == signs[j] for j in range(len(signs) - 1)):
                    continue
                if any((v % m) == r for v in seq):
                    total += 1
    return total

def gen_small(rng):
    tuples = [
        ([], 5, 0),
        ([7], 3, 1),
        ([5, 5], 2, 0),
        ([1, 2], 5, 0),
        ([1, 3, 2], 5, 2),
        ([2, 1, 3], 5, 2),
        ([3, 1, 2], 5, 0),
        ([1, 2, 3], 5, 0),
        ([1, 2, 1], 5, 1),
        ([4, 1, 4], 5, 4),
        ([-5, -1, -3], 7, 2),
        ([10**9, -10**9, 0], 3, 1),
        ([0, 0, 0, 0], 4, 0),
        ([1, 2, 3, 4], 2, 0),
        ([4, 3, 2, 1], 2, 0),
        ([1, 3, 2, 4], 5, 2),
        ([1, 3, 2, 4], 5, 3),
        ([2, 2, 1], 5, 2),
        ([1, 2, 2], 5, 2),
        ([5, 1, 4, 2], 3, 1),
        ([5, 1, 4, 2], 3, 2),
        ([9, 8, 7, 6, 5], 5, 4),
        ([5, 6, 7, 8, 9], 5, 4),
        ([1, 2, 3, 4, 5], 5, 0),
        ([5, 4, 3, 2, 1], 5, 0),
        ([1, 4, 2, 5, 3], 5, 2),
        ([3, 4, 5], 1, 0),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 6)
        m = rng.randint(1, 4)
        r = rng.randint(0, m - 1)
        a = [rng.randint(-5, 5) for _ in range(n)]
        tuples.append((a, m, r))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 300
        m = rng.choice([2, 7, 13, 64])
        r = rng.randint(0, m - 1)
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        tuples.append((a, m, r))
    return tuples
