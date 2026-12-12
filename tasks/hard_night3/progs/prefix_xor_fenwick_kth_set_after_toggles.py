import random

SPEC = '''
prefix_xor_fenwick_kth_set_after_toggles(n, initial_bits, operations)

Maintain a dynamic bitset of length n under point toggles and answer online prefix queries.

Arguments:
- n: integer number of bit positions, 0 <= n <= 200000.
- initial_bits: list of n integers, each 0 or 1. Bit i is at index i.
- operations: list of operations applied in order. Each operation is a tuple:
  - ('toggle', i): flip bit i, where 0 <= i < n.
  - ('query', m, k): consider prefix bits indices 0, 1, ..., m-1, where 0 <= m <= n. Find the position of the kth set bit in that prefix, counting set bits from left to right and using 1-based k, where 1 <= k <= n. If the prefix contains fewer than k set bits, return the failure value -1.

Return value:
- A list of integers, one answer per query operation, in the same order as the queries.

Rules:
- Indices are 0-based.
- The kth set bit is 1-based.
- The failure value is -1.
- Operations are online: a query sees all toggles before it and no toggles after it.
- The function must handle n up to 200000 and up to 200000 operations in about one second.
- Arguments and return values are plain Python literals.

Worked example:
n = 8
initial_bits = [1, 0, 1, 1, 0, 1, 0, 0]
operations = [('query', 8, 2), ('toggle', 2), ('query', 8, 2), ('query', 5, 3)]

Initial set positions are {0, 2, 3, 5}.
- query(8, 2): second set bit is at position 2.
- toggle(2): bit 2 becomes 0, so set positions become {0, 3, 5}.
- query(8, 2): second set bit is at position 3.
- query(5, 3): prefix indices 0..4 contain bits [1, 0, 0, 1, 0], only 2 set bits, so return -1.

Return [2, 3, -1].
'''

ENTRY = "prefix_xor_fenwick_kth_set_after_toggles"

def brute(n, initial_bits, operations):
    bits = list(initial_bits)
    answers = []
    for op in operations:
        if op[0] == 'toggle':
            i = op[1]
            bits[i] ^= 1
        elif op[0] == 'query':
            m = op[1]
            k = op[2]
            seen = 0
            pos = -1
            for idx in range(m):
                if bits[idx]:
                    seen += 1
                    if seen == k:
                        pos = idx
                        break
            answers.append(pos)
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [0], [('query', 1, 1)]),
        (1, [1], [('query', 1, 1)]),
        (2, [1, 1], [('query', 2, 1), ('query', 2, 2), ('query', 2, 3)]),
        (3, [1, 0, 1], [('query', 3, 2)]),
        (3, [0, 0, 0], [('query', 3, 1)]),
        (3, [1, 1, 1], [('query', 0, 1)]),
        (4, [1, 1, 1, 1], [('query', 4, 4)]),
        (4, [1, 1, 1, 1], [('query', 4, 5)]),
        (5, [1, 0, 1, 0, 1], [('toggle', 2), ('query', 5, 2)]),
        (5, [1, 0, 1, 0, 1], [('toggle', 0), ('query', 5, 1)]),
        (6, [1, 0, 0, 1, 0, 0], [('query', 6, 2), ('query', 4, 2)]),
        (6, [1, 0, 0, 1, 0, 0], [('query', 4, 3)]),
        (7, [0, 1, 0, 1, 0, 1, 0], [('query', 7, 3)]),
        (7, [0, 1, 0, 1, 0, 1, 0], [('query', 6, 3)]),
        (7, [0, 1, 0, 1, 0, 1, 0], [('query', 5, 3)]),
        (8, [1, 0, 1, 1, 0, 1, 0, 0], [('query', 8, 2), ('toggle', 2), ('query', 8, 2), ('query', 5, 3)]),
        (2, [1, 0], [('toggle', 1), ('query', 2, 2)]),
        (2, [0, 1], [('toggle', 1), ('query', 2, 1)]),
        (3, [1, 1, 1], [('toggle', 1), ('query', 3, 2)]),
        (4, [0, 1, 0, 1], [('toggle', 1), ('toggle', 3), ('query', 4, 1)]),
        (5, [1, 1, 1, 1, 1], [('toggle', 0), ('toggle', 2), ('toggle', 4), ('query', 5, 2)]),
        (5, [1, 1, 1, 1, 1], [('toggle', 0), ('toggle', 2), ('toggle', 4), ('query', 5, 3)]),
        (6, [1, 0, 1, 0, 1, 0], [('query', 6, 3), ('toggle', 5), ('query', 6, 4)]),
        (6, [1, 0, 1, 0, 1, 0], [('query', 6, 4)]),
        (9, [1, 1, 1, 1, 1, 1, 1, 1, 1], [('query', 9, 9)]),
        (9, [1, 1, 1, 1, 1, 1, 1, 1, 1], [('query', 9, 10)]),
        (10, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [('query', 10, 1)]),
        (10, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [('toggle', 5), ('query', 10, 1)]),
        (10, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [('toggle', 5), ('query', 5, 1)]),
        (10, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [('toggle', 5), ('query', 6, 1)]),
    ]
    for _ in range(5):
        n = rng.randint(0, 8)
        bits = [rng.randint(0, 1) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if rng.random() < 0.5 or n == 0:
                ops.append(('toggle', rng.randrange(n) if n else 0))
            else:
                ops.append(('query', rng.randrange(0, n + 1), rng.randrange(1, n + 1)))
        cases.append((n, bits, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        initial_bits = [1 if rng.random() < 0.5 else 0 for _ in range(n)]
        operations = []
        for _ in range(200000):
            if rng.random() < 0.5:
                operations.append(('toggle', rng.randrange(n)))
            else:
                m = rng.randrange(0, n + 1)
                k = rng.randrange(1, n + 1)
                operations.append(('query', m, k))
        cases.append((n, initial_bits, operations))
    return cases
