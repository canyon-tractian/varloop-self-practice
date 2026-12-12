SPEC = '''
xor_basis_kth_nearest_batch(basis, queries, k)

Given a static GF(2) basis and many query vectors, return for each query the kth nearest basis-generated codeword by XOR distance.

Input rules:
- basis is always the identity matrix of size n: basis[i] == 1 << i for i in range(n).
- 0 <= n <= 64.
- queries is a list of n-bit integers, length at most 1000.
- k is an integer with 1 <= k <= 2^n.
- XOR distance between two n-bit integers is the Hamming distance of their bitwise XOR.
- The basis-generated codewords are all integers obtainable as XOR combinations of basis vectors; for the identity basis this is every n-bit integer exactly once.
- For each query, sort codewords by (distance, codeword integer value). Return the codeword at position k (1-based).
- Return a list of n-bit integers, one per query, in the same order as queries. Empty queries return [].

Largest tested sizes: n = 64, up to 1000 queries, k up to 2^64. A correct solution must finish all three largest cases in about a second.

Worked example:
basis = [1, 2], queries = [0], k = 2
Codewords and distances to 0: 0 -> 0, 1 -> 1, 2 -> 1, 3 -> 2.
Sorted by (distance, codeword): (0, 0), (1, 1), (1, 2), (2, 3).
The 2nd codeword is 1, so the return value is [1].
'''

ENTRY = "xor_basis_kth_nearest_batch"

def brute(basis, queries, k):
    m = len(basis)
    codewords = []
    for mask in range(1 << m):
        code = 0
        for i in range(m):
            if (mask >> i) & 1:
                code ^= basis[i]
        codewords.append(code)
    out = []
    for q in queries:
        arr = [(bin(code ^ q).count("1"), code) for code in codewords]
        arr.sort(key=lambda item: item)
        out.append(arr[k - 1][1])
    return out

def gen_small(rng):
    tuples = [
        ([], [], 1),
        ([], [0], 1),
        ([1], [0], 1),
        ([1], [0], 2),
        ([1, 2], [0], 1),
        ([1, 2], [0], 2),
        ([1, 2], [0], 3),
        ([1, 2], [0], 4),
        ([1, 2], [3], 1),
        ([1, 2], [3], 4),
        ([1, 2, 4], [7], 1),
        ([1, 2, 4], [7], 8),
        ([1, 2, 4], [5], 2),
        ([1, 2, 4], [5], 5),
        ([1, 2, 4, 8], [15], 1),
        ([1, 2, 4, 8], [15], 16),
        ([1, 2, 4, 8], [10], 9),
        ([1, 2, 4, 8], [10], 16),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        basis = [1 << i for i in range(n)]
        qcount = rng.randint(0, 3)
        queries = [rng.getrandbits(n) if n else 0 for _ in range(qcount)]
        k = rng.randint(1, 1 << n)
        tuples.append((basis, queries, k))
    return tuples

def gen_large(rng):
    n = 64
    basis = [1 << i for i in range(n)]
    q1 = rng.getrandbits(n)
    q2 = rng.getrandbits(n)
    q3 = rng.getrandbits(n)
    return [
        (basis, [0, 1, (1 << n) - 1], 1),
        (basis, [q1, q2], 1 << n),
        (basis, [q1, q2, q3], (1 << (n - 1)) + 1),
    ]
