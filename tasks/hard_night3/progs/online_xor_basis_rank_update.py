SPEC = '''
online_xor_basis_rank_update(n, r, operations)

You are given a vector space over GF(2) of dimension n. Vectors are represented as nonnegative integers whose bit i (0-based) is coordinate i. r is a fixed rank budget.

Process operations in order. Maintain the set S of vectors accepted by insert operations. For ('insert', v), accept v only if v is linearly independent from S and rank(S) < r; otherwise ignore it. For ('query', t), append True to the answer list iff rank(S) == r and t is in the span of S; otherwise append False. Return the list of booleans, one per query, in query order.

Rules: rank(S) is the dimension of span(S); the span of the empty set contains only 0. Bits outside 0..n-1 are not allowed.

Input limits: 0 <= n <= 100, 0 <= r <= n, 0 <= len(operations) <= 2000, and every vector is a nonnegative integer with only bits 0..n-1 set. The solution must handle the largest inputs in about one second.

Worked example: online_xor_basis_rank_update(2, 1, [('insert', 1), ('insert', 2), ('query', 3), ('query', 1)]) returns [False, True]. The first insert is accepted; the second is ignored because rank is already 1. The span is {0, 1}; 3 is not in it, while 1 is.
'''

ENTRY = "online_xor_basis_rank_update"

def brute(n, r, operations):
    def rank_of(vectors):
        basis = [0] * n
        for v in vectors:
            x = v
            while x:
                i = (x & -x).bit_length() - 1
                if basis[i]:
                    x ^= basis[i]
                else:
                    basis[i] = x
                    break
        return sum(1 for b in basis if b)

    def in_span_enum(vectors, t):
        if t == 0:
            return True
        m = len(vectors)
        for mask in range(1, 1 << m):
            x = 0
            for j in range(m):
                if (mask >> j) & 1:
                    x ^= vectors[j]
            if x == t:
                return True
        return False

    accepted = []
    answers = []
    for op in operations:
        kind = op[0]
        v = op[1]
        if kind == 'insert':
            if rank_of(accepted) < r and rank_of(accepted + [v]) > rank_of(accepted):
                accepted.append(v)
        elif kind == 'query':
            if rank_of(accepted) == r and in_span_enum(accepted, v):
                answers.append(True)
            else:
                answers.append(False)
    return answers

def gen_small(rng):
    cases = [
        (0, 0, []),
        (0, 0, [('query', 0)]),
        (1, 0, [('insert', 1), ('query', 1)]),
        (1, 0, [('query', 0)]),
        (1, 1, [('insert', 1), ('query', 1)]),
        (1, 1, [('insert', 1), ('insert', 1), ('query', 1)]),
        (2, 1, [('insert', 1), ('insert', 2), ('query', 3), ('query', 1)]),
        (2, 2, [('insert', 1), ('insert', 2), ('query', 3)]),
        (2, 2, [('insert', 1), ('insert', 1), ('insert', 2), ('query', 3)]),
        (3, 2, [('insert', 1), ('insert', 2), ('insert', 4), ('query', 4)]),
        (3, 2, [('insert', 1), ('insert', 2), ('query', 3)]),
        (3, 3, [('insert', 1), ('insert', 2), ('insert', 4), ('query', 7)]),
        (4, 4, [('insert', 15), ('insert', 15), ('query', 15)]),
        (4, 1, [('insert', 15), ('insert', 1), ('query', 15)]),
        (2, 1, [('insert', 0), ('query', 0)]),
        (2, 0, [('insert', 3), ('query', 0)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        r = rng.randint(0, n)
        ops = []
        for _ in range(rng.randint(0, 8)):
            v = rng.getrandbits(n) if n else 0
            if rng.random() < 0.5:
                ops.append(('insert', v))
            else:
                ops.append(('query', v))
        cases.append((n, r, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100
        r = 50
        ops = []
        for i in range(2000):
            if i < 120:
                ops.append(('insert', rng.getrandbits(n)))
            elif rng.random() < 0.45:
                ops.append(('insert', rng.getrandbits(n)))
            else:
                ops.append(('query', rng.getrandbits(n)))
        cases.append((n, r, ops))
    return cases
