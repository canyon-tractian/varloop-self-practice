SPEC = '''
offline_rank_xor_batch_with_range_resets(n, m, initial, ops, queries)

You are given n vectors over GF(2)^m, represented as m-bit integers. Bit 0 is coordinate 0, bit 1 is coordinate 1, and so on. Initially vector i (1-based) is initial[i-1].

Apply the operations in the given order:
- ('xor', i, x): vector i ^= x.
- ('reset', k): vectors 1 through k become 0. k may be 0 or n.

After all operations, answer every query (l, r), with 1 <= l <= r <= n, by returning the rank over GF(2) of the set {vector i : l <= i <= r}. Duplicates do not increase rank.

Return a list of integers, one rank per query, in query order.

Limits: 1 <= n <= 2000, 1 <= m <= 60, 0 <= len(ops) <= 20000, 0 <= len(queries) <= 20000. Every initial value and xor value is in [0, 2^m - 1]. A correct solution must handle the largest sizes in about one second.

Worked example:
offline_rank_xor_batch_with_range_resets(
    3, 2, [1, 2, 3],
    [('xor', 1, 3), ('reset', 1)],
    [(1, 3), (2, 3)]
)
returns [2, 2].
After the xor, vector 1 is 1 ^ 3 = 2; after reset k=1, vector 1 is 0. The remaining vectors are 0, 2, 3. Vectors 2 and 3 are independent over GF(2), so both queried sets have rank 2.
'''

ENTRY = "offline_rank_xor_batch_with_range_resets"

def brute(n, m, initial, ops, queries):
    v = list(initial)
    for op in ops:
        if op[0] == 'xor':
            _, i, x = op
            v[i - 1] ^= x
        elif op[0] == 'reset':
            _, k = op
            for j in range(k):
                v[j] = 0
        else:
            raise ValueError('unknown op')
    ans = []
    for l, r in queries:
        basis = [0] * m
        for vec in v[l - 1:r]:
            x = vec
            while x:
                p = (x & -x).bit_length() - 1
                if basis[p]:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    break
        ans.append(sum(1 for b in basis if b))
    return ans

def gen_small(rng):
    return [
        (1, 1, [0], [], [(1, 1)]),
        (1, 1, [1], [], [(1, 1)]),
        (2, 2, [0, 0], [], [(1, 2)]),
        (2, 2, [1, 1], [], [(1, 2)]),
        (2, 2, [1, 2], [], [(1, 2)]),
        (3, 2, [1, 2, 3], [], [(1, 3)]),
        (3, 2, [1, 2, 3], [('xor', 1, 3)], [(1, 3)]),
        (3, 2, [1, 2, 3], [('reset', 1)], [(1, 3)]),
        (3, 2, [1, 2, 3], [('reset', 2)], [(1, 3)]),
        (3, 2, [1, 2, 3], [('reset', 3)], [(1, 3)]),
        (4, 3, [1, 2, 4, 7], [], [(1, 4)]),
        (4, 3, [1, 2, 4, 7], [('xor', 4, 7)], [(1, 4)]),
        (4, 3, [1, 2, 4, 7], [('xor', 1, 7)], [(1, 4)]),
        (5, 2, [1, 2, 3, 1, 2], [], [(1, 5)]),
        (5, 2, [1, 2, 3, 1, 2], [('xor', 1, 3)], [(1, 5)]),
        (2, 3, [5, 6], [('xor', 2, 1)], [(1, 2)]),
        (2, 3, [5, 6], [('xor', 1, 5)], [(1, 2)]),
        (1, 5, [31], [('xor', 1, 31)], [(1, 1)]),
        (1, 5, [31], [('xor', 1, 16)], [(1, 1)]),
        (6, 2, [1, 1, 2, 2, 3, 3], [], [(1, 6)]),
        (6, 2, [1, 1, 2, 2, 3, 3], [('reset', 3)], [(1, 6)]),
        (6, 2, [1, 1, 2, 2, 3, 3], [('reset', 4)], [(1, 6)]),
        (3, 1, [1, 1, 1], [], [(1, 3)]),
        (3, 1, [0, 0, 0], [], [(1, 3)]),
        (4, 4, [15, 15, 15, 15], [], [(1, 4)]),
        (4, 4, [1, 2, 4, 8], [], [(1, 4)]),
        (4, 4, [1, 2, 4, 8], [('xor', 4, 15)], [(1, 4)]),
        (2, 2, [3, 3], [('xor', 1, 3), ('xor', 2, 3)], [(1, 2)]),
        (2, 2, [3, 3], [('xor', 1, 1), ('xor', 2, 2)], [(1, 2)]),
        (5, 3, [0, 1, 2, 3, 4], [('reset', 2)], [(1, 5), (3, 5)]),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2000
        m = 60
        mask = (1 << m) - 1
        initial = [rng.randint(0, mask) for _ in range(n)]
        ops = []
        for _ in range(20000):
            if rng.random() < 0.7:
                ops.append(('xor', rng.randint(1, n), rng.randint(0, mask)))
            else:
                ops.append(('reset', rng.randint(0, n)))
        queries = []
        for _ in range(20000):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            queries.append((l, r))
        out.append((n, m, initial, ops, queries))
    return out
