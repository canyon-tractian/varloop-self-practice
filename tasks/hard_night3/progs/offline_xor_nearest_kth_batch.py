import random

SPEC = '''
offline_xor_nearest_kth_batch(codewords, queries, k, n)

Given m codewords and q queries, all represented as nonnegative integers below 2^n, compute for each query the k codewords whose XOR distance to the query is smallest. XOR distance is the Hamming weight of codeword XOR query.

Return a list of length len(queries). For query i, the returned list contains indices into codewords, sorted by (xor_distance(codewords[j], queries[i]), j) ascending. If k <= 0, return an empty list for that query. If k > m, return all m indices sorted by the same key. If codewords is empty, return an empty list for every query. Ties are broken by lower codeword index first.

Input size limits: 0 <= n <= 32, 0 <= len(codewords) <= 5000, 0 <= len(queries) <= 5000, and k is an integer. The largest allowed case is n = 32, m = 5000, q = 5000, k = 3, and a correct solution must finish all such cases in about a second.

Worked example:
offline_xor_nearest_kth_batch([5, 7], [6], 2, 4)
returns [[1, 0]]
because 5 XOR 6 = 3 has distance 2 and 7 XOR 6 = 1 has distance 1, so index 1 comes first.
'''

ENTRY = "offline_xor_nearest_kth_batch"

def brute(codewords, queries, k, n):
    def dist(a, b):
        return bin(a ^ b).count("1")

    results = []
    m = len(codewords)
    for query in queries:
        if k <= 0 or m == 0:
            results.append([])
            continue
        order = sorted(range(m), key=lambda j: (dist(codewords[j], query), j))
        results.append(order[:k])
    return results

def gen_small(rng):
    return [
        ([], [0], 1, 4),
        ([1], [], 1, 4),
        ([], [], 1, 4),
        ([5], [3], 1, 4),
        ([5, 7], [6], 1, 4),
        ([5, 7], [6], 2, 4),
        ([5, 7], [6], 3, 4),
        ([0, 0], [0], 2, 4),
        ([3, 5], [6], 2, 4),
        ([1, 2, 4, 8], [15], 4, 4),
        ([0], [0], 1, 0),
        ([1], [1], 1, 1),
        ([1, 0], [1], 2, 1),
        ([9, 10, 11, 12], [15], 2, 4),
        ([15], [0], 1, 4),
        ([15, 0], [15], 2, 4),
        ([7, 8, 9], [15], 3, 4),
        ([2, 3, 6, 7], [5], 4, 3),
        ([1, 3, 5, 7], [6], 2, 3),
        ([4, 5, 6, 7], [1], 4, 3),
        ([0, 1, 2, 3, 4, 5, 6, 7], [7], 8, 3),
        ([15], [0], 1, 4),
        ([0, 0, 0], [0, 0], 2, 4),
        ([1, 2, 4, 8, 16], [31], 5, 5),
        ([31], [31], 1, 5),
        ([16, 17, 18, 19], [31], 2, 5),
        ([0, 31], [15], 2, 5),
        ([10, 20, 30], [5, 15, 25], 2, 5),
        ([1], [1], 0, 1),
        ([1], [1], -1, 1),
    ]

def gen_large(rng):
    n = 32
    m = 5000
    q = 5000
    k = 3
    cases = []
    for _ in range(3):
        codewords = [rng.getrandbits(n) for _ in range(m)]
        queries = [rng.getrandbits(n) for _ in range(q)]
        cases.append((codewords, queries, k, n))
    return cases
