SPEC = '''
streaming_kth_query_after_inserts_with_xor_prefix(ops)

ops is a list of operations. Each operation is one of:
  ('insert', x): insert nonnegative integer x into the multiset;
  ('query', k): ask for the kth smallest element of the current multiset.

Maintain xor_prefix, initially 0. On ('insert', x), add x to the multiset and set xor_prefix ^= x. On ('query', k):
  - if k < 1 or k > current multiset size, append None;
  - otherwise let y be the kth smallest element (1-based) and append y XOR xor_prefix.

Return a list of answers in query order.

Limits: len(ops) <= 150000; 0 <= x < 2**31; k is an integer. The largest inputs must be handled in about one second.

Worked example:
ops = [('insert', 5), ('insert', 3), ('query', 1), ('insert', 7), ('query', 2)]
xor_prefix becomes 5 after the first insert, 6 after the second, and 1 after the third.
Query 1: kth smallest is 3, answer 3 XOR 6 = 5.
Query 2: kth smallest is 5, answer 5 XOR 1 = 4.
Return [5, 4].
'''

ENTRY = "streaming_kth_query_after_inserts_with_xor_prefix"

def brute(ops):
    multiset = []
    xor_prefix = 0
    answers = []
    for op in ops:
        if op[0] == 'insert':
            x = op[1]
            multiset.append(x)
            xor_prefix ^= x
        elif op[0] == 'query':
            k = op[1]
            if k < 1 or k > len(multiset):
                answers.append(None)
            else:
                y = sorted(multiset)[k - 1]
                answers.append(y ^ xor_prefix)
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        [],
        [('insert', 0)],
        [('insert', 5), ('query', 1)],
        [('insert', 5), ('query', 2)],
        [('insert', 5), ('query', 0)],
        [('insert', 7), ('insert', 7), ('query', 2)],
        [('insert', 0), ('insert', 0), ('query', 1)],
        [('insert', 2**31 - 1), ('query', 1)],
        [('insert', 1), ('insert', 2), ('insert', 3), ('query', 2)],
        [('insert', 9), ('insert', 1), ('insert', 9), ('query', 2)],
        [('insert', 4), ('insert', 4), ('insert', 2), ('query', 3)],
        [('query', 1)],
        [('insert', 2), ('query', 1), ('insert', 2), ('query', 2)],
        [('insert', 2**31 - 1), ('insert', 2**31 - 1), ('query', 1)],
    ]
    while len(cases) < 30:
        ops = []
        size = 0
        for _ in range(rng.randint(0, 12)):
            if size == 0 or rng.random() < 0.65:
                ops.append(('insert', rng.randint(0, 10)))
                size += 1
            else:
                ops.append(('query', rng.randint(1, size)))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for n in (150000, 140000, 130000):
        ops = []
        size = 0
        for i in range(n):
            if i % 3 == 2 and size > 0:
                ops.append(('query', rng.randint(1, size)))
            else:
                ops.append(('insert', rng.randint(0, 2**31 - 1)))
                size += 1
        cases.append((ops,))
    return cases
