import random

SPEC = '''
bitset_sparse_count_under_suffix_clears(n, operations)

Maintain a sparse bitset of length n and answer suffix-count queries under suffix-clear operations.

Arguments:
- n: non-negative integer, the bitset length. 0 <= n <= 150000.
- operations: list of operation tuples. Each tuple is one of:
  - ("set", i): set bit i to 1. Requires 0 <= i <= n - 1.
  - ("clear_suffix", i): clear every bit j with j >= i. Requires 0 <= i <= n.
  - ("count_suffix", i): ask how many set bits exist in bits j with j >= i. Requires 0 <= i <= n.

Return value:
- A list of integers, one for each ("count_suffix", i) operation, in the order those operations appear.

Rules:
- The bitset starts all zeros.
- clear_suffix(i) affects bits i, i+1, ..., n-1 only.
- count_suffix(n) is always 0.
- The solution must handle n and len(operations) up to 150000 in about one second.

Worked example:
bitset_sparse_count_under_suffix_clears(5, [("set", 0), ("set", 2), ("set", 4), ("clear_suffix", 2), ("count_suffix", 0), ("count_suffix", 2), ("count_suffix", 3)])
returns [1, 0, 0]
because bits 2 and 4 are cleared by clear_suffix(2), leaving only bit 0 set.
'''

ENTRY = "bitset_sparse_count_under_suffix_clears"

def brute(n, operations):
    bits = [0] * n
    answers = []
    for op in operations:
        kind = op[0]
        if kind == "set":
            i = op[1]
            bits[i] = 1
        elif kind == "clear_suffix":
            i = op[1]
            for j in range(i, n):
                bits[j] = 0
        elif kind == "count_suffix":
            i = op[1]
            answers.append(sum(bits[i:]))
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        (0, []),
        (1, []),
        (1, [("count_suffix", 0)]),
        (1, [("set", 0), ("count_suffix", 0)]),
        (2, [("set", 0), ("set", 1), ("count_suffix", 0)]),
        (2, [("set", 0), ("set", 1), ("count_suffix", 1)]),
        (3, [("set", 0), ("set", 1), ("set", 2), ("clear_suffix", 1), ("count_suffix", 0), ("count_suffix", 1)]),
        (3, [("set", 2), ("clear_suffix", 0), ("count_suffix", 0)]),
        (5, [("set", 0), ("set", 2), ("set", 4), ("clear_suffix", 2), ("count_suffix", 0), ("count_suffix", 2), ("count_suffix", 3)]),
        (4, [("set", 1), ("clear_suffix", 2), ("count_suffix", 1)]),
        (4, [("set", 1), ("clear_suffix", 1), ("count_suffix", 1)]),
        (4, [("set", 3), ("clear_suffix", 4), ("count_suffix", 4)]),
        (4, [("set", 3), ("clear_suffix", 4), ("count_suffix", 3)]),
        (6, [("set", 0), ("set", 5), ("clear_suffix", 3), ("count_suffix", 0), ("count_suffix", 3), ("count_suffix", 6)]),
        (6, [("set", 2), ("set", 4), ("clear_suffix", 3), ("count_suffix", 2), ("count_suffix", 3)]),
        (7, [("set", 0), ("set", 1), ("set", 2), ("set", 3), ("set", 4), ("set", 5), ("set", 6), ("clear_suffix", 4), ("count_suffix", 0), ("count_suffix", 4)]),
        (8, [("set", 7), ("clear_suffix", 0), ("set", 7), ("count_suffix", 0)]),
        (8, [("set", 0), ("set", 7), ("clear_suffix", 1), ("count_suffix", 0), ("count_suffix", 1)]),
        (5, [("count_suffix", 5)]),
        (5, [("set", 4), ("count_suffix", 5)]),
        (5, [("set", 4), ("count_suffix", 4)]),
        (3, [("set", 0), ("set", 1), ("set", 2), ("clear_suffix", 0), ("set", 2), ("count_suffix", 0)]),
        (3, [("set", 0), ("set", 1), ("set", 2), ("clear_suffix", 2), ("set", 1), ("count_suffix", 1)]),
        (4, [("set", 0), ("set", 1), ("set", 2), ("set", 3), ("clear_suffix", 2), ("set", 3), ("count_suffix", 2)]),
        (4, [("set", 0), ("set", 1), ("set", 2), ("set", 3), ("clear_suffix", 2), ("set", 2), ("count_suffix", 2)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        ops = []
        for _ in range(rng.randint(0, 10)):
            r = rng.random()
            if n > 0 and r < 0.35:
                ops.append(("set", rng.randrange(n)))
            elif r < 0.7:
                ops.append(("clear_suffix", rng.randint(0, n)))
            else:
                ops.append(("count_suffix", rng.randint(0, n)))
        cases.append((n, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        ops = []
        for _ in range(150000):
            r = rng.random()
            if r < 0.35:
                ops.append(("set", rng.randrange(n)))
            elif r < 0.65:
                ops.append(("clear_suffix", rng.randint(0, n)))
            else:
                ops.append(("count_suffix", rng.randint(0, n)))
        cases.append((n, ops))
    return cases
