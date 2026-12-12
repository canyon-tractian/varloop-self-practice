SPEC = '''
online_xor_basis_rank_query(inserts, target)

You are given a list `inserts` of integers and a fixed integer `target`. Process the integers in `inserts` one at a time. Maintain the vector space over GF(2) spanned by the integers inserted so far, where vector addition is bitwise XOR.

After each insertion, record a pair `(rank, contains)`:
- `rank` is the dimension over GF(2) of the span of the inserted integers after that step.
- `contains` is `True` if `target` is the XOR of some subset of the inserted integers after that step, otherwise `False`. The empty subset is allowed, so `target == 0` is always contained after at least one insertion.

Return a list of tuples, one tuple per insertion, in insertion order. If `inserts` is empty, return an empty list.

Rules:
- `inserts` is a list of integers.
- `0 <= x < 2**24` for every inserted integer `x`.
- `0 <= target < 2**24`.
- `len(inserts) <= 30000`.
- The solution must handle the largest sizes in about a second.
- Return only plain Python literals: a list of `(int, bool)` tuples.

Worked example:
`online_xor_basis_rank_query([3, 5, 6], 6)` returns
`[(1, False), (2, True), (2, True)]`.
After inserting `3`, the span is `{0, 3}`. After inserting `5`, the span is `{0, 3, 5, 6}`, so `6` is contained. Inserting `6` adds nothing new to the span.
'''

ENTRY = "online_xor_basis_rank_query"

def brute(inserts, target):
    inserted = []
    out = []
    for x in inserts:
        inserted.append(x)
        m = len(inserted)
        vectors = []
        for mask in range(1, 1 << m):
            v = 0
            for j in range(m):
                if (mask >> j) & 1:
                    v ^= inserted[j]
            vectors.append(v)

        basis = {}
        for v in vectors:
            u = v
            while u:
                b = u.bit_length() - 1
                if b in basis:
                    u ^= basis[b]
                else:
                    basis[b] = u
                    break
        rank = len(basis)
        contains = (target == 0) or any(v == target for v in vectors)
        out.append((rank, bool(contains)))
    return out

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 123),
        ([0], 0),
        ([0], 1),
        ([7], 7),
        ([7], 3),
        ([7, 7], 0),
        ([7, 7], 7),
        ([5, 3], 6),
        ([5, 3], 7),
        ([12, 10], 6),
        ([8, 9], 1),
        ([15, 1], 14),
        ([15, 1], 15),
        ([0, 0, 0], 0),
        ([0, 0, 0], 1),
        ([1, 2, 4, 8], 15),
        ([1, 2, 4, 8], 16),
        ([2, 4, 8], 14),
        ([3, 5], 6),
        ([3, 5], 7),
        ([0, 5, 5, 10], 10),
        ([0, 5, 5, 10], 7),
        ([2**24 - 1], 2**24 - 1),
        ([2**24 - 1, 2**24 - 1], 0),
        ([0, 2**24 - 1], 2**24 - 1),
        ([2**24 - 1, 1], 2**24 - 2),
        ([2**24 - 1, 1], 2**24 - 1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        inserts = [rng.randint(0, 15) for _ in range(n)]
        target = rng.randint(0, 15)
        cases.append((inserts, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        inserts = [rng.getrandbits(24) for _ in range(30000)]
        target = rng.getrandbits(24)
        cases.append((inserts, target))
    return cases
