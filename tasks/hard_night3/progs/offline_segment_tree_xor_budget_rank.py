SPEC = '''
offline_segment_tree_xor_budget_rank(a, ops)

Given a list a of n nonnegative integers and a list ops of operations applied in order, return a list of answers for every rank query, in the order the rank queries appear.

Each op is a tuple:
  ('xor', l, r, x): for every index i with l <= i <= r, replace a[i] by a[i] ^ x.
  ('rank', l, r, y, b): answer is the number of indices i in [l, r] such that a[i] <= y and popcount(a[i]) <= b.

popcount(v) is the number of 1 bits in the binary representation of v.

Rules:
- 0 <= l <= r < n.
- 0 <= x, y < 2^20 and 0 <= b <= 20.
- Every value in a is a nonnegative integer < 2^20.
- ops length m.
- Return a list of integers, one answer per rank op, in query order.
- Sizes: n <= 200000 and m <= 200000. The solution must handle the largest sizes in about a second.
- Brute force is not acceptable for large inputs.

Worked example:
a = [1, 6, 3]
ops = [('xor', 0, 2, 5), ('rank', 0, 2, 4, 1)]
After the xor: [4, 3, 6].
The rank query counts indices with value <= 4 and popcount <= 1. Only index 0 qualifies, so the answer is [1].
'''

ENTRY = "offline_segment_tree_xor_budget_rank"

def brute(a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        kind = op[0]
        if kind == 'xor':
            _, l, r, x = op
            for i in range(l, r + 1):
                arr[i] ^= x
        elif kind == 'rank':
            _, l, r, y, b = op
            count = 0
            for i in range(l, r + 1):
                v = arr[i]
                if v <= y and bin(v).count('1') <= b:
                    count += 1
            answers.append(count)
        else:
            raise ValueError(f"unknown op: {kind}")
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], []),
        ([0], [('rank', 0, 0, 0, 0)]),
        ([0], [('rank', 0, 0, 0, 1)]),
        ([5], [('rank', 0, 0, 5, 2)]),
        ([5], [('rank', 0, 0, 4, 2)]),
        ([5], [('rank', 0, 0, 5, 1)]),
        ([1, 2, 3, 4], [('xor', 0, 3, 1), ('rank', 0, 3, 3, 1)]),
        ([7, 7, 7], [('rank', 0, 2, 7, 3)]),
        ([7, 7, 7], [('rank', 0, 2, 6, 3)]),
        ([0, 0, 0], [('rank', 0, 2, 0, 0)]),
        ([0, 0, 0], [('rank', 0, 2, 0, 1)]),
        ([8, 8, 8], [('rank', 0, 2, 8, 0)]),
        ([8, 8, 8], [('rank', 0, 2, 8, 1)]),
        ([3, 6, 9], [('xor', 0, 2, 0), ('rank', 0, 2, 9, 2)]),
        ([3, 6, 9], [('xor', 1, 1, 5), ('rank', 0, 2, 15, 3)]),
        ([1, 2, 4, 8], [('xor', 0, 3, 15), ('rank', 0, 3, 15, 4)]),
        ([10, 20, 30], [('rank', 0, 0, 10, 1), ('rank', 1, 2, 30, 2)]),
        ([2, 4, 8, 16], [('xor', 0, 1, 2), ('rank', 0, 3, 16, 1)]),
        ([15, 15, 15], [('rank', 0, 2, 15, 3), ('rank', 0, 2, 15, 4)]),
    ]
    for _ in range(35):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 9)):
            if n == 0:
                break
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(0, 15)
                ops.append(('xor', l, r, x))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                y = rng.randint(0, 15)
                b = rng.randint(0, 4)
                ops.append(('rank', l, r, y, b))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    limit = (1 << 20) - 1
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, limit) for _ in range(n)]
        ops = []
        for _ in range(200000):
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                x = rng.randint(0, limit)
                ops.append(('xor', l, r, x))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                y = rng.randint(0, limit)
                b = rng.randint(0, 20)
                ops.append(('rank', l, r, y, b))
        cases.append((a, ops))
    return cases
