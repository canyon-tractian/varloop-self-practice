SPEC = '''
Given a list `vectors` of N nonnegative integers, each interpreted as a d-bit binary vector (d <= 16), and an integer k (1 <= k <= 3), choose k distinct indices from 0..N-1 and return the minimum possible value of the maximum pairwise XOR distance among the chosen vectors. XOR distance is the Hamming weight of the XOR of the two integer vectors. Duplicate vector values at different indices are distinct choices and have distance 0. If k < 1 or k > N, return None. If k == 1, return 0.

Input size limits: N up to 5000, d up to 16, and k in {1, 2, 3}. The largest inputs must be solved in about one second.

Worked example: min_xor_diameter_fixed_size([0, 3, 6, 15], 3) returns 2. The triple (0, 3, 6) has pairwise XOR distances 2, 2, and 2, and no triple can have maximum distance below 2.
'''

ENTRY = "min_xor_diameter_fixed_size"

def brute(vectors, k):
    import itertools
    if k < 1 or k > len(vectors):
        return None
    if k == 1:
        return 0
    best = None
    for idxs in itertools.combinations(range(len(vectors)), k):
        vals = [vectors[i] for i in idxs]
        current = 0
        for a in range(k):
            for b in range(a + 1, k):
                dist = (vals[a] ^ vals[b]).bit_count()
                if dist > current:
                    current = dist
        if best is None or current < best:
            best = current
    return best

def gen_small(rng):
    return [
        ([], 1),
        ([], 0),
        ([], 2),
        ([5], 1),
        ([5], 2),
        ([5], 0),
        ([0, 0], 2),
        ([0, 1], 2),
        ([0, 1, 2], 2),
        ([0, 2, 4], 2),
        ([0, 3, 5], 3),
        ([0, 1, 2], 3),
        ([0, 1, 1], 3),
        ([0, 3, 6, 9], 3),
        ([0, 1, 2, 3], 3),
        ([0, 1, 2, 3, 4], 3),
        ([7, 8, 9], 3),
        ([0, 15], 2),
        ([0, 15], 1),
        ([1, 2, 4, 8], 2),
        ([0, 15, 15], 3),
        ([10, 5], 2),
        ([12, 3], 2),
        ([6, 9], 2),
        ([15, 0, 15], 3),
        ([0, 1, 2, 3, 4, 5], 3),
        ([0, 1, 3, 2], 3),
        ([3, 12, 15], 3),
        ([5, 10, 15], 3),
        ([7, 8, 15], 3),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        vectors = [rng.getrandbits(16) for _ in range(5000)]
        out.append((vectors, 3))
    return out
