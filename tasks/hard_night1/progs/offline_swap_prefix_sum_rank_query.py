import random

SPEC = '''
offline_swap_prefix_sum_rank_query

Signature:
offline_swap_prefix_sum_rank_query(a, ops)

Arguments:
- a: a list of n integers, the initial array.
- ops: a list of operations applied in order. Each operation is either:
  - ('swap', i, j): swap a[i] and a[j].
  - ('query', k): ask a prefix-sum rank question for prefix length k.

For the current array, define prefix sums P_0, P_1, ..., P_n by:
P_0 = 0
P_t = a[0] + a[1] + ... + a[t-1] for 1 <= t <= n

For a query ('query', k), let v = P_k. The answer is the 1-based competition rank of v among the multiset {P_0, P_1, ..., P_n}:
answer = 1 + count(j in [0, n] : P_j < v)

Equal prefix sums receive the same rank.

Return value:
A list of integers, one answer per ('query', k) operation, in the order the queries appear in ops.

Rules:
- Swaps are applied exactly in the given order.
- k is always an integer with 0 <= k <= n.
- Swap indices are always valid.
- Inputs are valid; do not handle malformed operations.
- Return only the list of query answers.

Limits:
- 0 <= n <= 20000.
- 0 <= len(ops) <= 20000.
- Each array value is an integer with absolute value at most 10^9.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [2, 1, 3]
ops = [('swap', 0, 1), ('query', 1), ('query', 2), ('query', 3)]

After the swap, the array is [1, 2, 3].
Prefix sums are P_0 = 0, P_1 = 1, P_2 = 3, P_3 = 6.
Query k=1 asks for rank of 1: one prefix sum (0) is smaller, so answer is 2.
Query k=2 asks for rank of 3: two prefix sums (0, 1) are smaller, so answer is 3.
Query k=3 asks for rank of 6: three prefix sums (0, 1, 3) are smaller, so answer is 4.

Return: [2, 3, 4]
'''

ENTRY = "offline_swap_prefix_sum_rank_query"


def brute(a, ops):
    arr = list(a)
    answers = []
    for op in ops:
        if op[0] == 'swap':
            i, j = op[1], op[2]
            arr[i], arr[j] = arr[j], arr[i]
        elif op[0] == 'query':
            k = op[1]
            prefix = [0]
            s = 0
            for x in arr:
                s += x
                prefix.append(s)
            v = prefix[k]
            answers.append(1 + sum(1 for p in prefix if p < v))
        else:
            raise ValueError('unknown operation')
    return answers


def gen_small(rng):
    cases = [
        ([], [('query', 0)]),
        ([7], [('query', 0), ('query', 1)]),
        ([7], [('swap', 0, 0), ('query', 1)]),
        ([1, 2, 3], [('query', 2)]),
        ([5, 5, 5], [('query', 1), ('query', 2), ('query', 3)]),
        ([2, 2, 2], [('swap', 0, 2), ('query', 1), ('query', 2), ('query', 3)]),
        ([3, 1, 2], [('swap', 0, 1), ('query', 1), ('query', 2), ('query', 3)]),
        ([10**9, -10**9, 0], [('query', 1), ('query', 2), ('query', 3)]),
        ([-5, -5, -5], [('query', 1), ('query', 2), ('query', 3)]),
        ([1, 1, 2], [('swap', 0, 1), ('query', 1), ('query', 2), ('query', 3)]),
        ([4, -1, 4], [('swap', 0, 2), ('query', 1), ('query', 2), ('query', 3)]),
        ([0, 0, 0, 0], [('query', 0), ('query', 1), ('query', 2), ('query', 3), ('query', 4)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(-3, 3) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if n >= 2 and rng.random() < 0.5:
                i = rng.randrange(n)
                j = rng.randrange(n)
                ops.append(('swap', i, j))
            else:
                k = rng.randint(0, n)
                ops.append(('query', k))
        cases.append((a, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(-1000, 1000) for _ in range(n)]
        ops = []
        for _ in range(20000):
            if rng.random() < 0.5:
                i = rng.randrange(n)
                j = rng.randrange(n)
                ops.append(('swap', i, j))
            else:
                k = rng.randint(0, n)
                ops.append(('query', k))
        cases.append((a, ops))
    return cases
