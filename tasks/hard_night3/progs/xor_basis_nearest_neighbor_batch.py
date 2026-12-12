SPEC = '''
xor_basis_nearest_neighbor_batch(basis, queries)

You are given a dynamic basis: a list of vectors over GF(2)^n. Each vector is a list of 0/1 of length n.
The XOR distance between two vectors is their Hamming distance: the number of positions where they differ.

For each query vector, find the basis vector with minimal XOR distance to the query.
If several basis vectors attain the minimum distance, choose the one with the smallest basis index.
If the basis is empty, the answer for that query is None.
If queries is empty, return an empty list.

Return a list with one element per query, in query order. Each non-None element is a two-element list [basis_index, distance].

Input size limits:
- 0 <= n <= 64
- len(basis) <= 4000
- len(queries) <= 4000
- all vectors have length n
- duplicate basis vectors are allowed
- the solution must handle the largest sizes in about a second

Worked example:
basis = [[1, 0, 1], [0, 1, 1], [1, 1, 0]]
queries = [[1, 1, 0], [0, 0, 0]]
Return [[2, 0], [0, 2]]
'''

ENTRY = "xor_basis_nearest_neighbor_batch"

def brute(basis, queries):
    answers = []
    for query in queries:
        if not basis:
            answers.append(None)
            continue
        best_index = None
        best_distance = None
        for index, vector in enumerate(basis):
            distance = 0
            for q_bit, b_bit in zip(query, vector):
                if q_bit != b_bit:
                    distance += 1
            if best_distance is None or distance < best_distance:
                best_distance = distance
                best_index = index
        answers.append([best_index, best_distance])
    return answers

def gen_small(rng):
    cases = [
        ([], [[1, 0]]),
        ([[1, 0]], []),
        ([], []),
        ([[]], [[]]),
        ([[1]], [[1]]),
        ([[1, 0], [0, 1]], [[1, 1]]),
        ([[1, 1], [1, 1]], [[0, 0]]),
        ([[0, 0]], [[1, 1]]),
        ([[1, 0, 1], [0, 1, 1], [1, 1, 0]], [[1, 1, 0], [0, 0, 0]]),
        ([[1, 0]], [[0, 1], [1, 1]]),
        ([[1, 1]], [[1, 0], [0, 1]]),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[1, 1, 1]]),
        ([[1, 1, 1]], [[0, 0, 0]]),
        ([[1, 0], [1, 1]], [[0, 1]]),
        ([[0, 1], [1, 0]], [[1, 1]]),
        ([[1, 1, 0], [1, 0, 1], [0, 1, 1]], [[1, 1, 1]]),
        ([[1, 0, 0, 0]], [[0, 1, 0, 0]]),
        ([[1, 1, 1, 1]], [[1, 0, 1, 0]]),
    ]
    for _ in range(12):
        n = rng.randint(0, 4)
        basis_size = rng.randint(0, 4)
        query_size = rng.randint(0, 4)
        basis = [
            [rng.randint(0, 1) for _ in range(n)]
            for _ in range(basis_size)
        ]
        queries = [
            [rng.randint(0, 1) for _ in range(n)]
            for _ in range(query_size)
        ]
        cases.append((basis, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        basis = []
        queries = []
        for _ in range(4000):
            bits = rng.getrandbits(64)
            basis.append([(bits >> i) & 1 for i in range(64)])
        for _ in range(4000):
            bits = rng.getrandbits(64)
            queries.append([(bits >> i) & 1 for i in range(64)])
        cases.append((basis, queries))
    return cases
