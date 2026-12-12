SPEC = '''sparse_xor_basis_kth_nearest_rank_query(ops)

ops is a list of operations. Each operation is a tuple:
  ('insert', vector)  -- insert vector into the dynamic set; vector is a list of 0/1 of length n.
  ('query', query_vector, k)  -- ask for the kth-smallest Hamming xor distance from query_vector to the nearest inserted vector.

All vectors in one call have the same length n. The set has unique vectors: inserting an already-present vector changes nothing. Hamming xor distance between two equal-length 0/1 vectors is the number of positions where they differ.

Return a list of integers, one answer per query operation, in the order the queries appear. For a query, consider the distances from query_vector to every distinct inserted vector. If fewer than k distinct vectors have been inserted, return -1; otherwise return the kth smallest distance (1-based).

Limits: n <= 512; at most 5000 insert operations and at most 5000 query operations; k is an integer in [1, 100]. The solution must handle the largest sizes in about a second.

Worked example:
ops = [('insert', [0, 1, 1, 0]), ('insert', [1, 0, 1, 0]),
       ('query', [0, 0, 1, 0], 1), ('query', [0, 0, 1, 0], 2),
       ('query', [1, 1, 1, 1], 3)]
Distances from [0, 0, 1, 0] to the inserted vectors are 1 and 1, so k=1 and k=2 both answer 1. The last query has only 2 distinct inserted vectors, so k=3 answers -1.
Return: [1, 1, -1]
'''

ENTRY = "sparse_xor_basis_kth_nearest_rank_query"

def brute(ops):
    vectors = set()
    answers = []
    for op in ops:
        if op[0] == 'insert':
            vectors.add(tuple(op[1]))
        elif op[0] == 'query':
            query_vector = op[1]
            k = op[2]
            distances = []
            for vector in vectors:
                distance = 0
                for a, b in zip(query_vector, vector):
                    if a != b:
                        distance += 1
                distances.append(distance)
            if len(distances) < k:
                answers.append(-1)
            else:
                distances.sort()
                answers.append(distances[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([],),
        ([('insert', [0, 1, 0])],),
        ([('query', [0, 1, 0], 1)],),
        ([('insert', [0, 1, 0]), ('query', [0, 1, 0], 1)],),
        ([('insert', [0, 1, 0]), ('query', [0, 1, 0], 2)],),
        ([('insert', [1, 0]), ('insert', [1, 0]), ('query', [0, 1], 2)],),
        ([('insert', [0, 0]), ('insert', [1, 1]), ('query', [0, 1], 1), ('query', [0, 1], 2)],),
        ([('insert', [0, 0, 0]), ('insert', [1, 1, 1]), ('query', [0, 0, 0], 1), ('query', [0, 0, 0], 2)],),
        ([('insert', [1, 1, 1]), ('query', [0, 0, 0], 1)],),
        ([('insert', [0, 1, 0, 1]), ('query', [1, 0, 1, 0], 1)],),
        ([('insert', [0, 0]), ('insert', [0, 1]), ('insert', [1, 0]), ('query', [1, 1], 3)],),
        ([('insert', [0, 0, 0, 0]), ('query', [1, 1, 1, 1], 1)],),
    ]
    for _ in range(15):
        n = rng.randint(1, 6)
        m = rng.randint(0, 4)
        q = rng.randint(1, 3)
        ops = []
        for _ in range(m):
            ops.append(('insert', [rng.randint(0, 1) for _ in range(n)]))
        for _ in range(q):
            ops.append(('query', [rng.randint(0, 1) for _ in range(n)], rng.randint(1, 4)))
        cases.append((ops,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 512
        m = 5000
        q = 5000
        ops = []
        for _ in range(m):
            ops.append(('insert', [rng.randint(0, 1) for _ in range(n)]))
        for _ in range(q):
            ops.append(('query', [rng.randint(0, 1) for _ in range(n)], rng.randint(1, 100)))
        cases.append((ops,))
    return cases
