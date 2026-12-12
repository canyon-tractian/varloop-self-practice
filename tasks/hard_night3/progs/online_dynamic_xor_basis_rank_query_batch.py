SPEC = '''online_dynamic_xor_basis_rank_query_batch

Signature:
    online_dynamic_xor_basis_rank_query_batch(inserts, queries)

inserts is a list of nonnegative integers given in online insertion order.
queries is a list of nonnegative integers.
All integers are bit vectors over GF(2), represented as Python ints.

The function must simulate maintaining a maximal xor basis as inserts are added,
then answer every query. It returns a list of the same length as queries.
Each element is a tuple (in_span, rank):
  - in_span is True iff the query vector is an xor of some subset of inserts.
  - rank is the dimension of the span of inserts over GF(2).

Rules:
  - Duplicate inserts are allowed.
  - Insert 0 is allowed and does not increase rank.
  - Queries may repeat and may equal inserted vectors.
  - The answer rank is the same for every query in the returned list.
  - Return only plain Python literals: list of tuples of bool and int.

Input size limits:
  - 0 <= len(inserts) <= 20000
  - 0 <= len(queries) <= 20000
  - 0 <= x < 2**60 for every x in inserts and queries
  - A solution must handle the largest limits in about one second.

Worked example:
    inserts = [10, 6]
    queries = [12, 1]
    returns [(True, 2), (False, 2)]
    because 10 xor 6 = 12, so the span is {0, 10, 6, 12}, rank 2.
'''

ENTRY = "online_dynamic_xor_basis_rank_query_batch"

def brute(inserts, queries):
    # Obviously correct for tiny inputs: enumerate all subset xors and compute rank by elimination.
    n = len(inserts)
    span = set()
    for mask in range(1 << n):
        v = 0
        for i in range(n):
            if (mask >> i) & 1:
                v ^= inserts[i]
        span.add(v)

    # Rank via Gaussian elimination over GF(2).
    basis = {}
    for x in inserts:
        v = x
        while v:
            b = v.bit_length() - 1
            if b in basis:
                v ^= basis[b]
            else:
                basis[b] = v
                break
    rank = len(basis)

    return [(q in span, rank) for q in queries]

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [0, 5, 2**59]),
        ([0], [0, 1]),
        ([5], [5, 6, 0]),
        ([5, 5], [0, 5]),
        ([0b1010, 0b0110], [0b1100, 0b0001]),
        ([1, 2, 4, 8], [15, 16, 0]),
        ([7, 5, 3], [5, 7, 0]),
        ([2**59, 2**59], [0, 2**59]),
        ([0b1111, 0b0001], [0b1110, 0b1111]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        inserts = [rng.getrandbits(4) for _ in range(n)]
        queries = [rng.getrandbits(4) for _ in range(rng.randint(0, 5))]
        tuples.append((inserts, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        inserts = [rng.getrandbits(60) for _ in range(20000)]
        queries = [rng.getrandbits(60) for _ in range(20000)]
        tuples.append((inserts, queries))
    return tuples
