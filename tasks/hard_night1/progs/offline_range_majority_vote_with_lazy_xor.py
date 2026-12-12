SPEC = '''offline_range_majority_vote_with_lazy_xor(n, a, k, ops)

Given an array a of length n (0-based), a fixed window size k (1 <= k <= n), and a list ops of operations applied in order. Each operation is either:
- ('set', i, v): set a[i] = v, where 0 <= i < n and 0 <= v <= 255; or
- ('query', l): ask about the current window a[l:l+k], where 0 <= l <= n-k.

For each query, compute the frequency of each residue in the current window. Let maxf be the maximum frequency. Let S be the set of residues whose frequency equals maxf. Return the XOR of all values in S; the XOR of an empty set is 0. Return a list of ints, one per query, in query order.

Limits: n up to 200000, len(ops) up to 200000, k up to n, residues are 0..255. All operations are valid. A solution must handle the largest sizes in about a second.

Worked example:
n = 5
a = [1, 2, 2, 3, 3]
k = 3
ops = [('query', 0), ('set', 0, 3), ('query', 0), ('query', 2)]
Output: [2, 2, 3]
'''

ENTRY = "offline_range_majority_vote_with_lazy_xor"

def brute(n, a, k, ops):
    arr = list(a)
    ans = []
    for op in ops:
        if op[0] == 'set':
            _, i, v = op
            arr[i] = v
        elif op[0] == 'query':
            _, l = op
            window = arr[l:l + k]
            counts = {}
            for x in window:
                counts[x] = counts.get(x, 0) + 1
            if not counts:
                ans.append(0)
                continue
            maxf = max(counts.values())
            xor = 0
            for x, c in counts.items():
                if c == maxf:
                    xor ^= x
            ans.append(xor)
        else:
            raise ValueError('unknown operation')
    return ans

def gen_small(rng):
    cases = [
        (1, [7], 1, [('query', 0)]),
        (1, [0], 1, [('query', 0)]),
        (1, [255], 1, [('query', 0)]),
        (2, [5, 5], 2, [('query', 0)]),
        (2, [5, 5], 2, [('query', 0), ('set', 0, 6), ('query', 0)]),
        (3, [1, 2, 3], 3, [('query', 0)]),
        (3, [4, 4, 4], 3, [('query', 0)]),
        (4, [9, 9, 9, 9], 2, [('query', 0), ('query', 1), ('query', 2)]),
        (4, [1, 1, 2, 2], 2, [('query', 0), ('query', 1), ('query', 2)]),
        (5, [1, 2, 2, 3, 3], 3, [('query', 0), ('set', 0, 3), ('query', 0), ('query', 2)]),
        (5, [7, 7, 7, 7, 7], 4, [('query', 0), ('query', 1)]),
        (6, [0, 255, 0, 255, 0, 255], 3, [('query', 0), ('query', 1), ('query', 2), ('query', 3)]),
        (6, [1, 1, 1, 2, 2, 2], 3, [('query', 0), ('query', 3)]),
        (6, [1, 2, 1, 2, 1, 2], 4, [('query', 0), ('query', 1), ('query', 2)]),
        (7, [3, 3, 3, 3, 3, 3, 3], 7, [('query', 0)]),
        (7, [5, 5, 5, 5, 5, 5, 6], 7, [('query', 0)]),
        (7, [5, 5, 5, 5, 5, 6, 6], 7, [('query', 0)]),
        (8, [1, 2, 3, 4, 1, 2, 3, 4], 4, [('query', 0), ('query', 4)]),
        (8, [1, 1, 2, 2, 3, 3, 4, 4], 4, [('query', 0), ('query', 4)]),
        (5, [8, 8, 8, 8, 8], 5, [('set', 0, 9), ('query', 0)]),
        (5, [8, 8, 8, 8, 8], 5, [('set', 0, 9), ('set', 1, 9), ('query', 0)]),
        (5, [8, 8, 8, 8, 8], 5, [('set', 0, 9), ('set', 1, 9), ('set', 2, 9), ('query', 0)]),
        (5, [8, 8, 8, 8, 8], 5, [('set', 0, 9), ('set', 1, 9), ('set', 2, 9), ('set', 3, 9), ('query', 0)]),
        (5, [8, 8, 8, 8, 8], 5, [('set', 0, 9), ('set', 1, 9), ('set', 2, 9), ('set', 3, 9), ('set', 4, 9), ('query', 0)]),
        (4, [1, 2, 3, 4], 2, [('query', 0), ('query', 1), ('query', 2)]),
        (4, [1, 2, 3, 4], 3, [('query', 0), ('query', 1)]),
        (9, [1, 2, 3, 4, 5, 6, 7, 8, 9], 3, [('query', 0), ('query', 3), ('query', 6)]),
        (6, [10, 20, 30, 40, 50, 60], 2, [('query', 0), ('query', 1), ('query', 2), ('query', 3), ('query', 4)]),
    ]
    for _ in range(5):
        n = rng.randint(1, 6)
        k = rng.randint(1, n)
        a = [rng.randint(0, 7) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 4)):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randint(0, 7)))
            else:
                ops.append(('query', rng.randrange(n - k + 1)))
        cases.append((n, a, k, ops))
    return cases

def gen_large(rng):
    n = 200000
    k1 = 100000
    a1 = [rng.randrange(256) for _ in range(n)]
    ops1 = ([('set', rng.randrange(n), rng.randrange(256)) for _ in range(100000)] +
            [('query', rng.randrange(n - k1 + 1)) for _ in range(100000)])
    k2 = 200000
    a2 = [7] * n
    ops2 = [('query', 0) for _ in range(200000)]
    k3 = 150000
    a3 = [i % 256 for i in range(n)]
    ops3 = ([('set', rng.randrange(n), rng.randrange(256)) for _ in range(100000)] +
            [('query', rng.randrange(n - k3 + 1)) for _ in range(100000)])
    return [(n, a1, k1, ops1), (n, a2, k2, ops2), (n, a3, k3, ops3)]
