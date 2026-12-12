import random

SPEC = '''
Given a vector space over GF(2) of dimension n, maintain a multiset of n-bit vectors under insertions and deletions.

Operations are tuples:
- ('add', vec): insert one copy of vec.
- ('del', vec): remove one copy of vec. Guaranteed to be present.
- ('query', vec): after all previous operations, report the rank of the XOR span of the distinct vectors currently present, and whether vec lies in that span.

Function signature:
dynamic_xor_linear_basis_rank_after_deletes(n, ops)

Return value:
A list of [rank, contains] for every 'query' operation, in the order they occur. rank is an integer from 0 to n. contains is a boolean.

Rules:
- n is between 1 and 14 inclusive.
- len(ops) is between 0 and 800 inclusive.
- Every vec is a list of n integers, each 0 or 1.
- Deletion removes one copy; a vector is present iff its count is positive.
- The span is over the distinct present vectors, not over multiplicities.
- The largest cases, n = 14 and len(ops) = 800, must be handled in about a second.

Worked example:
dynamic_xor_linear_basis_rank_after_deletes(2, [('add', [1, 0]), ('add', [1, 1]), ('query', [0, 1]), ('del', [1, 0]), ('query', [1, 1])])
returns [[2, True], [1, True]]

Explanation: after the two adds the span is {00, 10, 11, 01}, so the first query has rank 2 and 01 is contained. After deleting one copy of 10, only 11 remains, so the second query has rank 1 and 11 is contained.
'''

ENTRY = "dynamic_xor_linear_basis_rank_after_deletes"


def brute(n, ops):
    def vec_to_int(v):
        return int(''.join(map(str, v)), 2)

    def gf2_rank(vecs):
        basis = [0] * n
        for v in vecs:
            x = v
            for i in range(n - 1, -1, -1):
                if (x >> i) & 1:
                    if basis[i]:
                        x ^= basis[i]
                    else:
                        basis[i] = x
                        break
        return sum(1 for b in basis if b)

    counts = {}
    result = []
    for op in ops:
        kind = op[0]
        if kind == 'add':
            key = tuple(op[1])
            counts[key] = counts.get(key, 0) + 1
        elif kind == 'del':
            key = tuple(op[1])
            counts[key] -= 1
            if counts[key] == 0:
                del counts[key]
        elif kind == 'query':
            present = list(counts.keys())
            k = len(present)
            subset_xors = []
            for mask in range(1, 1 << k):
                x = 0
                for i, v in enumerate(present):
                    if (mask >> i) & 1:
                        x ^= vec_to_int(v)
                subset_xors.append(x)
            rank = gf2_rank(subset_xors)
            target = vec_to_int(op[1])
            if target == 0:
                contains = True
            else:
                contains = gf2_rank(subset_xors + [target]) == rank
            result.append([rank, contains])
    return result


def gen_small(rng):
    cases = [
        (1, []),
        (1, [('query', [1])]),
        (1, [('query', [0])]),
        (1, [('add', [0]), ('query', [0])]),
        (1, [('add', [1]), ('query', [1])]),
        (1, [('add', [1]), ('del', [1]), ('query', [1])]),
        (1, [('add', [1]), ('add', [1]), ('del', [1]), ('query', [1])]),
        (2, [('add', [1, 0]), ('add', [1, 1]), ('query', [0, 1])]),
        (2, [('add', [1, 0]), ('add', [1, 0]), ('query', [1, 0])]),
        (2, [('add', [1, 0]), ('add', [0, 1]), ('query', [1, 1])]),
        (2, [('add', [1, 1]), ('add', [1, 0]), ('del', [1, 1]), ('query', [1, 1])]),
        (2, [('add', [1, 1]), ('add', [1, 0]), ('del', [1, 0]), ('query', [1, 1])]),
        (3, [('add', [1, 0, 0]), ('add', [0, 1, 0]), ('add', [0, 0, 1]), ('query', [1, 1, 1])]),
        (3, [('add', [1, 1, 1]), ('add', [1, 1, 0]), ('query', [0, 0, 1])]),
        (3, [('add', [1, 0, 0]), ('add', [1, 0, 0]), ('del', [1, 0, 0]), ('query', [1, 0, 0])]),
        (3, [('add', [0, 0, 0]), ('add', [1, 0, 0]), ('query', [0, 0, 0])]),
        (4, [('add', [1, 1, 1, 1]), ('add', [1, 1, 1, 0]), ('query', [0, 0, 0, 1])]),
        (4, [('add', [1, 0, 0, 0]), ('add', [0, 1, 0, 0]), ('add', [0, 0, 1, 0]), ('add', [0, 0, 0, 1]), ('query', [1, 1, 1, 1])]),
        (2, [('add', [1, 0]), ('add', [0, 1]), ('del', [1, 0]), ('del', [0, 1]), ('query', [1, 1])]),
        (2, [('add', [1, 1]), ('add', [1, 0]), ('add', [0, 1]), ('query', [1, 1]), ('query', [1, 0]), ('query', [0, 1])]),
    ]

    for _ in range(15):
        n = rng.randint(1, 3)
        ops = []
        counts = {}
        for _ in range(rng.randint(0, 7)):
            r = rng.random()
            if r < 0.45 or not counts:
                vec = [rng.randint(0, 1) for _ in range(n)]
                key = tuple(vec)
                ops.append(('add', vec))
                counts[key] = counts.get(key, 0) + 1
            elif r < 0.75:
                key = rng.choice(list(counts.keys()))
                vec = list(key)
                ops.append(('del', vec))
                counts[key] -= 1
                if counts[key] == 0:
                    del counts[key]
            else:
                vec = [rng.randint(0, 1) for _ in range(n)]
                ops.append(('query', vec))
        cases.append((n, ops))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 14
        ops = []
        counts = {}
        for _ in range(800):
            r = rng.random()
            if r < 0.55 or not counts:
                vec = [rng.randint(0, 1) for _ in range(n)]
                key = tuple(vec)
                ops.append(('add', vec))
                counts[key] = counts.get(key, 0) + 1
            elif r < 0.80:
                key = rng.choice(list(counts.keys()))
                vec = list(key)
                ops.append(('del', vec))
                counts[key] -= 1
                if counts[key] == 0:
                    del counts[key]
            else:
                vec = [rng.randint(0, 1) for _ in range(n)]
                ops.append(('query', vec))
        cases.append((n, ops))
    return cases
