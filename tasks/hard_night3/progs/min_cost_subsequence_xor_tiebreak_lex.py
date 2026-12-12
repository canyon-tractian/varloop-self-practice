import itertools

SPEC = '''
min_cost_subsequence_xor_tiebreak_lex(a, k)

Choose k distinct indices from the list a, 0-based and in increasing order,
minimizing the bitwise xor of the selected values a[i]. Among all choices
achieving the minimal xor, return the lexicographically smallest index tuple.

Signature:
    min_cost_subsequence_xor_tiebreak_lex(a, k)

Return value:
    (xor_value, indices)
    where xor_value is an int and indices is a tuple of k ints in increasing order.
    For k == 0, return (0, ()).

Rules:
    - a is a list of n ints with 0 <= a[i] < 64.
    - 0 <= k <= n.
    - indices are 0-based and increasing.
    - The xor is computed over the selected values.
    - Lexicographic tiebreak is by the selected index tuple.
    - Input limits: n <= 120, 0 <= k <= n, 0 <= a[i] < 64.
    - A correct solution must handle the largest inputs in about one second.

Worked example:
    a = [1, 2, 3, 4], k = 2
    The best xor is 1, achieved by indices (1, 2), since 2 xor 3 == 1.
    Return (1, (1, 2)).
'''

ENTRY = "min_cost_subsequence_xor_tiebreak_lex"

def brute(a, k):
    n = len(a)
    if k < 0 or k > n:
        raise ValueError("k out of range")
    if k == 0:
        return (0, ())
    best_xor = None
    best_idx = None
    for idxs in itertools.combinations(range(n), k):
        x = 0
        for i in idxs:
            x ^= a[i]
        if best_xor is None or x < best_xor or (x == best_xor and idxs < best_idx):
            best_xor = x
            best_idx = idxs
    return (best_xor, best_idx)

def gen_small(rng):
    cases = [
        ([], 0),
        ([0], 0),
        ([0], 1),
        ([7], 1),
        ([1, 2, 3], 0),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([5, 5, 5], 2),
        ([5, 5, 5], 3),
        ([1, 2, 3, 4], 2),
        ([1, 2, 3, 4], 1),
        ([1, 2, 3, 4], 4),
        ([0, 0, 0, 0], 2),
        ([3, 3, 3, 3], 2),
        ([6, 3, 5, 1], 2),
        ([8, 9, 10, 11], 2),
        ([15, 15, 1, 2], 2),
        ([0, 1, 2, 3, 4, 5], 3),
        ([7, 7, 7, 7, 7], 4),
        ([2, 4, 6, 8], 2),
        ([1, 1, 2, 2], 2),
        ([4, 4, 4, 4, 4, 4], 3),
        ([2, 3, 5, 7, 11], 2),
        ([9, 9, 9, 9, 9, 9, 9], 5),
        ([1, 2, 3, 4, 5, 6, 7, 8], 4),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(0, n)
        cases.append((a, k))
    return cases

def gen_large(rng):
    return [
        ([rng.randint(0, 63) for _ in range(120)], 60)
        for _ in range(3)
    ]
