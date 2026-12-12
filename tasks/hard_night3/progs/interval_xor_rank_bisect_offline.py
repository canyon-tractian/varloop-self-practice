SPEC = '''
interval_xor_rank_bisect_offline(a, ops, B)

You are given a list a of n nonnegative integers and a list ops of operations.
All values in a and all thresholds set by operations are B-bit integers, i.e. in [0, 2^B - 1].
The initial XOR threshold is t = 0.

Define xor_rank(v, t) as the number of set bits in v XOR t.

Each operation is one of:
- ('set', t): set the current XOR threshold t.
- ('count', l, r, k): count indices i with 0 <= l <= i <= r < n such that xor_rank(a[i], t) <= k.

Return a list of integers: for every ('count', l, r, k) operation, in the order the operations appear, append the number of indices counted. Operations of type ('set', t) produce no output.

Rules:
- 0 <= n <= 120000.
- 0 <= len(ops) <= 120000.
- 1 <= B <= 20.
- Every value in a and every t in a ('set', t) operation is in [0, 2^B - 1].
- For ('count', l, r, k), 0 <= l <= r < n and 0 <= k <= B.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3], B = 2, ops = [('set', 0), ('count', 0, 2, 1), ('set', 3), ('count', 0, 2, 0)].
After set 0, xor_rank(1, 0) = 1, xor_rank(2, 0) = 1, xor_rank(3, 0) = 2, so the first count is 2.
After set 3, xor_rank(1, 3) = 1, xor_rank(2, 3) = 1, xor_rank(3, 3) = 0, so the second count is 1.
Return [2, 1].
'''

ENTRY = "interval_xor_rank_bisect_offline"

def brute(a, ops, B):
    t = 0
    out = []
    for op in ops:
        kind = op[0]
        if kind == 'set':
            t = op[1]
        elif kind == 'count':
            _, l, r, k = op
            c = 0
            for i in range(l, r + 1):
                if bin(a[i] ^ t).count('1') <= k:
                    c += 1
            out.append(c)
        else:
            raise ValueError('unknown operation')
    return out

def gen_small(rng):
    edge_cases = [
        ([], [], 4),
        ([], [('set', 3)], 4),
        ([0], [('count', 0, 0, 0)], 1),
        ([1], [('count', 0, 0, 0)], 1),
        ([1], [('count', 0, 0, 1)], 1),
        ([1], [('set', 1), ('count', 0, 0, 0)], 1),
        ([1], [('set', 1), ('count', 0, 0, 0), ('set', 0), ('count', 0, 0, 0)], 1),
        ([1, 2], [('set', 0), ('count', 0, 1, 1)], 2),
        ([1, 2, 3], [('set', 0), ('count', 0, 2, 1)], 2),
        ([3, 3, 3], [('set', 3), ('count', 0, 2, 0)], 2),
        ([0, 1, 2, 3], [('set', 3), ('count', 0, 3, 2)], 2),
        ([0, 1, 2, 3], [('set', 3), ('count', 0, 3, 1)], 2),
        ([5], [('set', 5), ('count', 0, 0, 2)], 3),
        ([5], [('set', 6), ('count', 0, 0, 1)], 3),
        ([5], [('set', 6), ('count', 0, 0, 2)], 3),
        ([7], [('set', 7), ('count', 0, 0, 3)], 3),
        ([7], [('set', 0), ('count', 0, 0, 2)], 3),
        ([4], [('set', 4), ('count', 0, 0, 1)], 3),
        ([4], [('set', 5), ('count', 0, 0, 1)], 3),
        ([4], [('set', 6), ('count', 0, 0, 1)], 3),
        ([4], [('set', 7), ('count', 0, 0, 1)], 3),
        ([0, 1, 2, 3, 4, 5, 6, 7], [('set', 7), ('count', 0, 7, 3)], 3),
        ([0, 1, 2, 3, 4, 5, 6, 7], [('set', 7), ('count', 0, 7, 0)], 3),
        ([0, 1, 2, 3, 4, 5, 6, 7], [('set', 7), ('count', 0, 7, 1)], 3),
        ([1, 1, 2, 2, 3, 3], [('set', 3), ('count', 0, 5, 1)], 2),
    ]
    random_tuples = []
    for _ in range(8):
        B = rng.randint(1, 3)
        n = rng.randint(0, 6)
        a = [rng.randrange(1 << B) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n > 0 and rng.random() < 0.6:
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                k = rng.randrange(B + 1)
                ops.append(('count', l, r, k))
            else:
                ops.append(('set', rng.randrange(1 << B)))
        random_tuples.append((a, ops, B))
    return edge_cases + random_tuples

def gen_large(rng):
    tuples = []
    n = 120000
    m = 120000
    B = 20
    for _ in range(3):
        a = [rng.randrange(1 << B) for _ in range(n)]
        ops = []
        for _ in range(m):
            if rng.random() < 0.45:
                ops.append(('set', rng.randrange(1 << B)))
            else:
                l = rng.randrange(n)
                r = rng.randrange(l, n)
                k = rng.randrange(B + 1)
                ops.append(('count', l, r, k))
        tuples.append((a, ops, B))
    return tuples
