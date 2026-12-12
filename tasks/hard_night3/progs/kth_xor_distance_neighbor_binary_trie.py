SPEC = '''
Task: kth_xor_distance_neighbor_binary_trie(query, vectors, k)

Given a query binary string and a finite set of distinct binary strings of the same length, compute the kth nearest vector to the query under XOR distance (Hamming distance).

Rules:
- query and every vector in vectors are lists of 0 and 1 of length n.
- XOR distance between a and b is the number of indices i where a[i] != b[i].
- vectors contains distinct vectors.
- If k < 1 or k > len(vectors), return None.
- Otherwise order all vectors by (xor_distance, vector lexicographically as a list of 0/1). Return the kth vector (1-based).
- Return a list of ints length n, or None.

Input limits: 1 <= n <= 30, 0 <= len(vectors) <= 20000, 0 <= k <= 20000. The largest cases (n=30, len(vectors)=20000, k=100) must be solved in about a second.

Worked example:
query = [0, 1, 0, 1]
vectors = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 1, 1], [1, 1, 0, 1]]
k = 2
Distances: [0, 1, 0, 1] -> 0, [0, 1, 1, 1] -> 1, [1, 1, 0, 1] -> 1, [1, 0, 1, 0] -> 4.
Ordered by (distance, vector): [0, 1, 0, 1], [0, 1, 1, 1], [1, 1, 0, 1], [1, 0, 1, 0].
Return [0, 1, 1, 1].
'''

ENTRY = "kth_xor_distance_neighbor_binary_trie"

def brute(query, vectors, k):
    n = len(query)
    if k < 1:
        return None
    if k > len(vectors):
        return None
    qmask = 0
    for bit in query:
        qmask = (qmask << 1) | bit
    vset = set(tuple(v) for v in vectors)
    ordered = []
    for mask in range(1 << n):
        v = [(mask >> (n - 1 - i)) & 1 for i in range(n)]
        if tuple(v) in vset:
            dist = bin(mask ^ qmask).count("1")
            ordered.append((dist, v))
    ordered.sort(key=lambda item: (item[0], item[1]))
    return ordered[k - 1][1]

def gen_small(rng):
    cases = [
        ([0], [], 1),
        ([0], [ [0] ], 1),
        ([0], [ [0] ], 2),
        ([0], [ [0] ], 0),
        ([0, 1], [ [0, 1], [1, 0], [0, 0], [1, 1] ], 2),
        ([0, 1], [ [0, 1], [1, 0], [0, 0], [1, 1] ], 3),
        ([1, 1, 1], [ [1, 1, 1], [0, 0, 0], [1, 0, 1] ], 2),
        ([0, 0, 0, 0], [ [0, 0, 0, 0], [1, 1, 1, 1], [1, 0, 1, 0], [0, 1, 0, 1] ], 3),
        ([1, 0, 1, 0, 1], [ [1, 0, 1, 0, 1], [0, 1, 0, 1, 0], [1, 1, 0, 0, 1] ], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 4)
        m = rng.randint(0, 6)
        vectors = []
        seen = set()
        while len(vectors) < m:
            v = [rng.randint(0, 1) for _ in range(n)]
            t = tuple(v)
            if t not in seen:
                seen.add(t)
                vectors.append(v)
        q = [rng.randint(0, 1) for _ in range(n)]
        k = rng.randint(0, max(1, m + 1))
        cases.append((q, vectors, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30
        m = 20000
        vectors = []
        seen = set()
        while len(vectors) < m:
            v = [rng.randint(0, 1) for _ in range(n)]
            t = tuple(v)
            if t not in seen:
                seen.add(t)
                vectors.append(v)
        q = [rng.randint(0, 1) for _ in range(n)]
        k = 100
        cases.append((q, vectors, k))
    return cases
