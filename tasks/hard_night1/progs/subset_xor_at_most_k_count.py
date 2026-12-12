SPEC = '''
subset_xor_at_most_k_count(a, K)

Count the number of subsets of the list `a` whose bitwise XOR of the chosen elements is at most `K`.

Signature:
    subset_xor_at_most_k_count(a, K)

Arguments:
    a: a list of nonnegative integers. The list may contain duplicates. Subsets are distinguished by positions, not by distinct values.
    K: a nonnegative integer.

Return value:
    A Python integer: the number of subsets S of `a` such that xor(a[i] for i in S) <= K.
    The empty subset has XOR 0 and is included when K >= 0.
    The answer can be as large as 2^len(a), so it may exceed machine word size.

Rules:
    - Do not enumerate all subsets explicitly.
    - Input limits: 0 <= len(a) <= 10000, 0 <= a[i] < 4096, and 0 <= K < 4096.
    - The solution must handle the largest inputs in about one second.
    - Values are nonnegative; K is nonnegative.

Worked example:
    subset_xor_at_most_k_count([1, 2, 3], 2) == 6
    The qualifying subsets are: [], [1], [2], [1, 3], [2, 3], [1, 2, 3].
'''

ENTRY = "subset_xor_at_most_k_count"

def brute(a, K):
    n = len(a)
    total = 0
    for mask in range(1, 1 << n):
        x = 0
        for i in range(n):
            if (mask >> i) & 1:
                x ^= a[i]
        if x <= K:
            total += 1
    if 0 <= K:
        total += 1
    return total

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([0], 0),
        ([0], 10),
        ([7], 7),
        ([7], 6),
        ([3, 3], 0),
        ([3, 3], 3),
        ([5, 5, 5], 5),
        ([1, 2, 3], 3),
        ([1, 2, 3], 2),
        ([4, 4, 4, 4], 0),
        ([8, 8], 8),
        ([6, 7], 6),
        ([6, 7], 5),
        ([15], 15),
        ([15], 14),
        ([9, 9, 9, 9, 9], 9),
        ([2, 3, 1], 0),
        ([2, 3, 1], 1),
        ([2, 3, 1], 2),
        ([2, 3, 1], 3),
        ([2, 3, 1], 4),
        ([2, 3, 1], 5),
        ([2, 3, 1], 6),
        ([2, 3, 1], 7),
        ([2, 3, 1], 8),
    ]
    for _ in range(5):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        K = rng.randint(0, 7)
        cases.append((a, K))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 10000
        a = [rng.randrange(4096) for _ in range(n)]
        K = rng.randrange(4096)
        cases.append((a, K))
    return cases
