SPEC = '''
kth_xor_neighbor_nearest_batch(n, queries, inserted, k)

Task:
- n is an integer dimension, 0 <= n <= 30.
- Every vector is an n-bit mask represented as a Python int, 0 <= v < 2**n.
- queries is a list of n-bit masks. It may be empty and may contain repeated masks.
- inserted is a list of distinct n-bit masks, at most 5000 vectors.
- k is a positive integer.
- Hamming distance between two masks is the number of differing bits.
- For each query, compute the Hamming distance from that query to every inserted vector.
- Return the kth smallest such distance, counting inserted vectors once. If k > len(inserted), return None for that query.
- Return a list with one entry per query, in the same order as queries.

Input limits:
- 0 <= n <= 30
- len(inserted) <= 5000
- len(queries) <= 2000
- k >= 1
- The solution must handle the largest sizes in about a second.

Worked example:
kth_xor_neighbor_nearest_batch(3, [0, 7], [0, 1, 6], 2)
returns [1, 2]
because for query 0 the distances are [0, 1, 2], whose 2nd smallest is 1; for query 7 the distances are [3, 2, 1], whose 2nd smallest is 2.
'''

ENTRY = "kth_xor_neighbor_nearest_batch"

def brute(n, queries, inserted, k):
    result = []
    for query in queries:
        if not isinstance(k, int) or k < 1 or k > len(inserted):
            result.append(None)
            continue
        distances = []
        for vector in inserted:
            x = query ^ vector
            distance = 0
            while x:
                distance += x & 1
                x >>= 1
            distances.append(distance)
        distances.sort()
        result.append(distances[k - 1])
    return result

def gen_small(rng):
    cases = [
        (0, [0], [0], 1),
        (1, [1], [0], 1),
        (2, [0], [0, 1, 2, 3], 2),
        (2, [0], [0, 1, 2, 3], 5),
        (3, [0, 7], [0, 1, 6], 2),
        (4, [5], [5, 10, 0], 2),
        (4, [10], [5, 10, 0], 3),
        (5, [21], [10, 21, 0], 1),
        (5, [21], [10, 21, 0], 2),
        (6, [0b101010], [0b010101, 0b101010, 0b000000], 2),
        (6, [0b111111], [0b000000, 0b111111], 2),
        (7, [0b1111111], [0b0000000, 0b0000001, 0b1111110], 2),
        (8, [0b10101010], [0b01010101, 0b10101010], 1),
        (8, [0b10101010], [0b01010101, 0b10101010], 2),
        (9, [0b111111111], [0b000000000, 0b111111110, 0b000000001], 3),
    ]
    for _ in range(25):
        n = rng.randint(0, 4)
        size = 1 << n
        m = rng.randint(0, min(5, size))
        inserted = rng.sample(range(size), m)
        q = rng.randint(0, 4)
        queries = [rng.randint(0, size - 1) for _ in range(q)]
        k = rng.randint(1, m + 2)
        cases.append((n, queries, inserted, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30
        m = 5000
        q = 2000
        inserted = list({rng.getrandbits(n) for _ in range(m)})
        queries = [rng.getrandbits(n) for _ in range(q)]
        k = rng.randint(1, m)
        cases.append((n, queries, inserted, k))
    return cases
