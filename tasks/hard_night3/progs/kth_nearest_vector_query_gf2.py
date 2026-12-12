SPEC = '''
kth_nearest_vector_query_gf2(vectors, query, k) -> (distance, index)

Vectors are non-negative integers. Bit i (0-based, least significant bit) is the i-th GF(2) coordinate. Hamming distance is the number of differing bit positions, i.e. popcount(x xor query). The set may be large, unsorted, and contain duplicates.

Return (None, None) if vectors is empty or k is not an integer in [1, len(vectors)]. Otherwise return (d_k, i_k), where d_k is the k-th smallest distance (1-based k) and i_k is the smallest 0-based index among vectors achieving d_k.

Input limits: 0 <= len(vectors) <= 120000, bit length of every vector and query <= 512, and 1 <= k <= len(vectors). The largest cases must be handled in about a second.

Worked example: vectors=[5, 3], query=4, k=1. 5 xor 4 = 1 has distance 1; 3 xor 4 = 7 has distance 3. Return (1, 0).
'''

ENTRY = "kth_nearest_vector_query_gf2"

def brute(vectors, query, k):
    if not vectors:
        return (None, None)
    if not isinstance(k, int) or k < 1 or k > len(vectors):
        return (None, None)

    d = query.bit_length()
    for v in vectors:
        bl = v.bit_length()
        if bl > d:
            d = bl

    dists = []
    for v in vectors:
        dist = 0
        for b in range(d):
            if ((v >> b) & 1) != ((query >> b) & 1):
                dist += 1
        dists.append(dist)

    target = sorted(dists)[k - 1]
    for idx, dist in enumerate(dists):
        if dist == target:
            return (target, idx)
    return (None, None)

def gen_small(rng):
    cases = [
        ([], 0, 1),
        ([], 7, 0),
        ([1], 0, 0),
        ([1], 0, 2),
        ([0b101], 0b101, 1),
        ([0b101], 0b010, 1),
        ([0b000, 0b111], 0b000, 2),
        ([0b001, 0b010], 0b000, 2),
        ([0b000, 0b111, 0b000], 0b000, 1),
        ([5, 5, 3], 5, 2),
        ([0b111, 0b000], 0b111, 2),
        ([0b101, 0b011, 0b110], 0b100, 3),
        ([0b000] * 4, 0b000, 4),
        ([0b111] * 3, 0b000, 3),
    ]
    for _ in range(30):
        d = rng.randint(1, 8)
        n = rng.randint(0, 7)
        vectors = [rng.getrandbits(d) for _ in range(n)]
        query = rng.getrandbits(d)
        k = 1 if n == 0 else rng.randint(1, n)
        cases.append((vectors, query, k))
    return cases

def gen_large(rng):
    d = 512
    vectors1 = [rng.getrandbits(d) for _ in range(120000)]
    query1 = rng.getrandbits(d)
    k1 = rng.randint(1, len(vectors1))

    v = rng.getrandbits(d)
    vectors2 = [v] * 120000
    query2 = v
    k2 = 120000

    vectors3 = [0] * 60000 + [(1 << d) - 1] * 60000
    query3 = 0
    k3 = 60001

    return [
        (vectors1, query1, k1),
        (vectors2, query2, k2),
        (vectors3, query3, k3),
    ]
