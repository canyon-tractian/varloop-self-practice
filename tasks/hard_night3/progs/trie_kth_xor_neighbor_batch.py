SPEC = '''
trie_kth_xor_neighbor_batch(vectors, queries, k)

vectors is a list of n nonnegative integer bit masks, each with at most 24 bits.
queries is a list of m nonnegative integer bit masks, each with at most 24 bits.
k is a positive integer with 1 <= k <= n.
The distance between a vector v and a query q is the Hamming xor distance:
the number of bit positions where v and q differ.
For each query, consider all inserted vectors and sort them by distance ascending.
Ties are broken by smaller vector value first.
Return a list of length m. Entry i is the vector value of the kth nearest inserted
vector for queries[i], using 1-based k. If vectors is empty, return [None] * m.
If queries is empty, return [].
Duplicate inserted vectors are counted by multiplicity, but only the vector value is returned.

Input limits: n <= 4000, m <= 4000, k <= 100, and all masks have at most 24 bits.
A good solution must handle all three largest test cases in about one second total.

Worked example:
vectors = [5, 7, 12]
queries = [4]
k = 2
Distances from query 4: vector 5 -> 1, vector 7 -> 2, vector 12 -> 1.
Sorted by distance then vector value: [5, 12, 7].
The 2nd nearest vector is 12, so the return value is [12].
'''

ENTRY = "trie_kth_xor_neighbor_batch"

def brute(vectors, queries, k):
    vecs = list(vectors)
    if not vecs:
        return [None for _ in queries]
    result = []
    for q in queries:
        dists = []
        for v in vecs:
            d = bin(v ^ q).count('1')
            dists.append((d, v))
        dists.sort(key=lambda item: (item[0], item[1]))
        if k < 1 or k > len(dists):
            result.append(None)
        else:
            result.append(dists[k - 1][1])
    return result

def gen_small(rng):
    fixed = [
        ([], [1, 2], 1),
        ([5], [4], 1),
        ([5], [], 1),
        ([1, 2, 3], [0], 2),
        ([1, 2, 4], [0], 2),
        ([0], [0], 1),
        ([(1 << 24) - 1], [(1 << 24) - 1], 1),
        ([0, (1 << 24) - 1], [0], 2),
        ([5, 7, 12], [4], 2),
        ([3, 5, 6], [5], 1),
        ([9, 10, 11], [0], 3),
        ([10, 5], [15], 2),
    ]
    cases = list(fixed)
    for _ in range(20):
        n = rng.randint(0, 5)
        bits = rng.randint(0, 4)
        width = bits + 1
        vecs = [rng.getrandbits(width) for _ in range(n)]
        m = rng.randint(0, 3)
        qs = [rng.getrandbits(width) for _ in range(m)]
        k = rng.randint(1, n) if n else 1
        cases.append((vecs, qs, k))
    return cases

def gen_large(rng):
    cases = []
    for k in (1, 50, 100):
        vecs = [rng.getrandbits(24) for _ in range(4000)]
        qs = [rng.getrandbits(24) for _ in range(4000)]
        cases.append((vecs, qs, k))
    return cases
