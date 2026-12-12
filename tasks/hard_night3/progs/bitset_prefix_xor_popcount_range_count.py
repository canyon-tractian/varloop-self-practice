SPEC = '''
bitset_prefix_xor_popcount_range_count(A, masks, threshold)

A is a list of n nonnegative integers. Each A[i] is less than 2^B.
The prefix XORs are P[0] = 0 and P[i+1] = P[i] XOR A[i] for i = 0, ..., n-1,
so there are n+1 prefix values P[0..n].

For every mask in masks, count how many prefix values P[j] satisfy
popcount(P[j] XOR mask) <= threshold.

Return a list of length len(masks), where the j-th element is that count for masks[j].

Rules:
- n may be 0.
- masks may be empty.
- threshold is between 0 and B inclusive.
- All values are plain Python ints; return only a list of ints.
- Limits: n up to 500000, len(masks) up to 150, B up to 28.
  A correct solution must handle the largest inputs in about one second.

Worked example:
bitset_prefix_xor_popcount_range_count([1, 2, 3], [0, 1], 1)
Prefix XORs are [0, 1, 3, 0].
For mask 0, popcounts are [0, 1, 2, 0], so 3 prefixes are <= 1.
For mask 1, XORs are [1, 0, 2, 1], so 4 prefixes are <= 1.
Return [3, 4].
'''

ENTRY = "bitset_prefix_xor_popcount_range_count"


def brute(A, masks, threshold):
    prefixes = [0]
    acc = 0
    for x in A:
        acc ^= x
        prefixes.append(acc)
    result = []
    for mask in masks:
        cnt = 0
        for p in prefixes:
            if bin(p ^ mask).count("1") <= threshold:
                cnt += 1
        result.append(cnt)
    return result


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [0, 1], 2),
        ([0], [0], 0),
        ([1, 2, 3], [0, 1], 1),
        ([5], [5], 0),
        ([5], [5], 3),
        ([7, 8, 9, 10], [0, 15, 255], 4),
        ([1, 1, 1], [1], 1),
        ([2, 3, 1], [2, 3], 1),
        ([0, 0, 0], [0], 0),
        ([15], [15], 4),
        ([15], [15], 3),
        ([9, 6], [15], 2),
        ([3, 6, 5], [7, 14], 2),
        ([4, 4, 4, 4], [4], 1),
        ([1, 2, 4, 8], [15], 4),
        ([1, 2, 4, 8], [15], 3),
        ([10, 12, 14], [6, 10], 2),
        ([11, 13, 7], [5, 9], 3),
        ([2, 5, 7, 8], [3, 11], 2),
        ([1, 3, 5, 7, 9], [1, 3, 5], 2),
        ([8, 4, 2, 1], [15, 0], 4),
        ([6, 3, 5, 10], [7, 12], 3),
        ([9, 1, 2, 8], [10, 3], 2),
        ([12, 5, 9, 2], [7, 13], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        A = [rng.randint(0, 15) for _ in range(n)]
        m = rng.randint(0, 4)
        masks = [rng.randint(0, 15) for _ in range(m)]
        threshold = rng.randint(0, 4)
        cases.append((A, masks, threshold))
    return cases


def gen_large(rng):
    B = 28
    limit = 1 << B
    cases = []
    for _ in range(3):
        n = 500000
        A = [rng.randrange(limit) for _ in range(n)]
        m = 150
        masks = [rng.randrange(limit) for _ in range(m)]
        threshold = 14
        cases.append((A, masks, threshold))
    return cases
