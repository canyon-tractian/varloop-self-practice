import itertools

SPEC = '''
maximum_common_xor_subsequence_weighted(a, b, w)

Given two arrays a and b of nonnegative integers and a weight array w of the same length as a, find a common subsequence of a and b: a sequence of values that appears in the same relative order in both a and b.

For a chosen common subsequence, let its XOR be the bitwise XOR of its values, and let its weighted score be the sum of the weights w[i] of the chosen positions i in a. Among all common subsequences, first maximize the XOR; among those, maximize the weighted score. Return the maximum weighted score. The empty common subsequence has XOR 0 and weighted score 0.

Rules:
- a and b contain values in [0, 15].
- w contains integers in [0, 10^9].
- len(a), len(b) <= 1400.
- The solution must handle the largest sizes in about a second.
- Return only an integer.

Worked example:
maximum_common_xor_subsequence_weighted([1, 2, 3], [2, 3, 1], [10, 20, 30]) == 30
'''

ENTRY = "maximum_common_xor_subsequence_weighted"

def brute(a, b, w):
    best_xor = 0
    best_weight = 0
    n = len(a)
    m = len(b)
    for size_a in range(0, n + 1):
        for ia in itertools.combinations(range(n), size_a):
            vals_a = [a[i] for i in ia]
            weight = sum(w[i] for i in ia)
            for size_b in range(0, m + 1):
                if size_b != size_a:
                    continue
                for ib in itertools.combinations(range(m), size_b):
                    vals_b = [b[j] for j in ib]
                    if vals_a != vals_b:
                        continue
                    x = 0
                    for v in vals_a:
                        x ^= v
                    if x > best_xor or (x == best_xor and weight > best_weight):
                        best_xor = x
                        best_weight = weight
    return best_weight

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([], [1], []),
        ([1], [], [5]),
        ([1], [1], [7]),
        ([1], [2], [7]),
        ([1, 2], [2, 1], [3, 4]),
        ([1, 1], [1, 1], [5, 9]),
        ([2, 3], [2, 3], [10, 20]),
        ([3], [3], [30]),
        ([2], [2], [20]),
        ([1], [1], [10]),
        ([1, 2, 3], [2, 3, 1], [10, 20, 30]),
        ([15], [15], [10 ** 9]),
        ([15, 15], [15, 15], [10 ** 9, 10 ** 9]),
        ([0, 0], [0, 0], [5, 6]),
        ([7, 8, 9], [9, 8, 7], [1, 2, 3]),
        ([4, 5, 6, 7], [7, 6, 5, 4], [1, 2, 3, 4]),
        ([1, 2, 1, 2], [1, 2, 1, 2], [1, 2, 3, 4]),
        ([2, 1, 2, 1], [1, 2, 1, 2], [1, 2, 3, 4]),
        ([3, 3, 3], [3, 3], [1, 2, 3]),
        ([3, 3], [3, 3, 3], [1, 2]),
        ([5, 6], [5, 6], [0, 0]),
        ([5, 6], [6, 5], [5, 6]),
        ([9], [9], [0]),
        ([0], [0], [0]),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        a = [rng.randint(0, 3) for _ in range(n)]
        b = [rng.randint(0, 3) for _ in range(m)]
        w = [rng.randint(0, 20) for _ in range(n)]
        tuples.append((a, b, w))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1400
        m = 1400
        a = [rng.randint(0, 15) for _ in range(n)]
        b = [rng.randint(0, 15) for _ in range(m)]
        w = [rng.randint(0, 10 ** 9) for _ in range(n)]
        tuples.append((a, b, w))
    return tuples
