SPEC = '''
offline_range_xor_rank_batch(n, a, ops)

You are given an array a of length n and a list of operations applied in order.
Each operation is either:
  ('set', i, x): set a[i] to x.
  ('query', l, r, k): ask how many positions j in [l, r] have prefix-XOR rank k.

At any query time, compute prefix XORs p_i = a[0] xor a[1] xor ... xor a[i] for i = 0..n-1.
Let the distinct values of p_i be v_1 < v_2 < ... < v_s. The rank of a prefix XOR p is the index j such that v_j = p, i.e. rank(p) = j (1-based). If k > s, the answer is 0.
Return a list of integers, one answer per query in the order the queries appear.

Input limits:
- 0 <= n <= 5000
- 0 <= len(ops) <= 5000
- 0 <= a[i], x <= 2^20 - 1
- for queries, 0 <= l <= r < n and 1 <= k <= n
- operations are valid

A correct solution must handle the largest inputs in about one second.

Worked example:
n = 3
a = [1, 2, 3]
ops = [('query', 0, 2, 1), ('set', 0, 0), ('query', 0, 2, 1)]
Prefix XORs initially: [1, 3, 0]; distinct sorted: [0, 1, 3]; ranks: 0->1, 1->2, 3->3.
First query: positions with rank 1 are those with prefix XOR 0: i=2 only, answer 1.
After set a[0]=0, prefix XORs become [0, 2, 1]; distinct sorted: [0, 1, 2]; ranks: 0->1, 1->2, 2->3.
Second query: positions with rank 1 are those with prefix XOR 0: i=0 only, answer 1.
Return [1, 1].
'''

ENTRY = "offline_range_xor_rank_batch"

def brute(n, a, ops):
    a = list(a)
    answers = []
    for op in ops:
        if op[0] == 'set':
            _, i, x = op
            a[i] = x
        elif op[0] == 'query':
            _, l, r, k = op
            p = []
            acc = 0
            for v in a:
                acc ^= v
                p.append(acc)
            distinct = sorted(set(p))
            rank = {v: idx + 1 for idx, v in enumerate(distinct)}
            answers.append(sum(1 for i in range(l, r + 1) if rank.get(p[i]) == k))
        else:
            raise ValueError("unknown op")
    return answers

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [0], [('query', 0, 0, 1)]),
        (1, [2 ** 20 - 1], [('query', 0, 0, 1)]),
        (2, [7, 7], [('query', 0, 1, 1), ('query', 0, 1, 2)]),
        (3, [1, 2, 3], [('query', 0, 2, 1), ('set', 0, 0), ('query', 0, 2, 1)]),
        (3, [5, 5, 5], [('query', 0, 2, 1), ('query', 0, 2, 2)]),
        (4, [0, 0, 0, 0], [('query', 0, 3, 1)]),
        (4, [9, 9, 9, 9], [('query', 0, 3, 1), ('query', 0, 3, 2)]),
        (2, [1, 1], [('set', 0, 1), ('query', 0, 1, 1)]),
        (5, [3, 1, 4, 1, 5], [('query', 0, 4, 1), ('query', 1, 3, 2)]),
        (3, [2, 3, 5], [('set', 1, 0), ('query', 0, 2, 1)]),
        (6, [2 ** 20 - 1] * 6, [('query', 0, 5, 1), ('query', 0, 5, 2)]),
    ]
    for _ in range(15):
        n = rng.randint(1, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(1, 8)):
            if rng.random() < 0.5:
                ops.append(('set', rng.randrange(n), rng.randint(0, 7)))
            else:
                l = rng.randrange(n)
                r = rng.randint(l, n - 1)
                k = rng.randint(1, n)
                ops.append(('query', l, r, k))
        cases.append((n, a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        a = [rng.randrange(2 ** 20) for _ in range(n)]
        ops = []
        for _ in range(5000):
            if rng.random() < 0.6:
                ops.append(('set', rng.randrange(n), rng.randrange(2 ** 20)))
            else:
                l = rng.randrange(n)
                r = rng.randint(l, n - 1)
                k = rng.randint(1, n)
                ops.append(('query', l, r, k))
        cases.append((n, a, ops))
    return cases
