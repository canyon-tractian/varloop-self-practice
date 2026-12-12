import random

SPEC = '''
Given a bitset over universe positions 0..n-1, apply suffix-clear operations in order, then answer rank queries about the remaining bits.

Function signature:
bitset_dynamic_rank_under_suffix_clears(n, initial_bits, ops, queries)

Rules:
- n is an integer, 0 <= n <= 200000.
- initial_bits is a list of length n containing only 0 and 1.
- ops is a list of ("clear", p) operations. p is an integer, 0 <= p <= n. Applying ("clear", p) sets every bit at position i >= p to 0. p == n is a no-op; p == 0 clears the whole bitset.
- queries is a list of ("rank", x) queries. x is an integer, 0 <= x < n. After all operations, if bit x is 1, return its 0-based rank among the remaining set bits, i.e. the number of remaining set bits at positions < x. Otherwise return -1.
- Return a list of integers, one answer per query, in query order.

Input size limits:
- n <= 200000
- len(ops) <= 100000
- len(queries) <= 100000
- len(ops) + len(queries) <= 200000
- The largest allowed inputs must be handled in about a second.

Worked example:
n = 5
initial_bits = [1, 0, 1, 1, 0]
ops = [("clear", 2)]
queries = [("rank", 0), ("rank", 2), ("rank", 3), ("rank", 4)]
After the clear, bits at positions 2, 3, 4 become 0, so only position 0 remains set.
Return [0, -1, -1, -1].
'''

ENTRY = "bitset_dynamic_rank_under_suffix_clears"


def brute(n, initial_bits, ops, queries):
    bits = list(initial_bits)
    for op in ops:
        kind, p = op
        if kind == "clear":
            for i in range(p, n):
                bits[i] = 0
    answers = []
    for query in queries:
        kind, x = query
        if kind == "rank":
            if x < 0 or x >= n or bits[x] == 0:
                answers.append(-1)
            else:
                answers.append(sum(bits[:x]))
    return answers


def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [1], [], [("rank", 0)]),
        (1, [0], [], [("rank", 0)]),
        (3, [1, 1, 1], [("clear", 1)], [("rank", 0), ("rank", 1), ("rank", 2)]),
        (3, [1, 1, 1], [("clear", 0)], [("rank", 0), ("rank", 1), ("rank", 2)]),
        (3, [1, 1, 1], [("clear", 3)], [("rank", 0), ("rank", 1), ("rank", 2)]),
        (5, [1, 0, 1, 0, 1], [("clear", 2)], [("rank", 0), ("rank", 2), ("rank", 4)]),
        (5, [1, 1, 1, 1, 1], [("clear", 2), ("clear", 1)], [("rank", 0), ("rank", 1), ("rank", 2)]),
        (4, [1, 0, 1, 0], [("clear", 1)], [("rank", 0), ("rank", 2)]),
        (4, [0, 1, 1, 1], [("clear", 2)], [("rank", 0), ("rank", 1), ("rank", 2), ("rank", 3)]),
        (6, [1, 1, 1, 1, 1, 1], [("clear", 4)], [("rank", 3), ("rank", 4), ("rank", 5)]),
        (2, [1, 1], [("clear", 1), ("clear", 0)], [("rank", 0), ("rank", 1)]),
        (7, [1, 0, 0, 1, 0, 0, 1], [("clear", 3)], [("rank", 0), ("rank", 3), ("rank", 6)]),
        (3, [1, 1, 1], [("clear", 1)], [("rank", 0), ("rank", 1)]),
        (5, [1, 1, 1, 1, 1], [("clear", 5)], [("rank", 0), ("rank", 4)]),
        (5, [1, 1, 1, 1, 1], [("clear", 2), ("clear", 2)], [("rank", 0), ("rank", 1), ("rank", 2)]),
        (4, [1, 1, 1, 1], [("clear", 2)], [("rank", 0), ("rank", 1), ("rank", 2), ("rank", 3)]),
        (4, [1, 1, 1, 1], [("clear", 1)], [("rank", 0), ("rank", 1), ("rank", 2), ("rank", 3)]),
        (6, [1, 0, 1, 0, 1, 0], [("clear", 3)], [("rank", 0), ("rank", 2), ("rank", 4)]),
        (6, [1, 0, 1, 0, 1, 0], [("clear", 4)], [("rank", 0), ("rank", 2), ("rank", 4)]),
        (3, [1, 1, 1], [("clear", 2)], [("rank", 0), ("rank", 1), ("rank", 2)]),
        (8, [1, 1, 1, 1, 1, 1, 1, 1], [("clear", 5)], [("rank", i) for i in range(8)]),
        (5, [1, 1, 1, 1, 1], [("clear", 1), ("clear", 3)], [("rank", 0), ("rank", 1), ("rank", 2), ("rank", 3), ("rank", 4)]),
        (5, [1, 1, 1, 1, 1], [("clear", 4), ("clear", 2)], [("rank", 0), ("rank", 1), ("rank", 2), ("rank", 3), ("rank", 4)]),
        (4, [1, 0, 0, 1], [("clear", 3)], [("rank", 0), ("rank", 3)]),
        (5, [0, 0, 0, 0, 0], [("clear", 0)], [("rank", 0), ("rank", 4)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        initial_bits = [rng.randint(0, 1) for _ in range(n)]
        ops = [("clear", rng.randint(0, n)) for _ in range(rng.randint(0, 4))]
        queries = []
        if n > 0:
            queries = [("rank", rng.randint(0, n - 1)) for _ in range(rng.randint(0, 5))]
        cases.append((n, initial_bits, ops, queries))
    return cases


def gen_large(rng):
    n = 200000
    initial_bits_1 = [1 if rng.random() < 0.5 else 0 for _ in range(n)]
    ops_1 = [("clear", rng.randint(0, n)) for _ in range(100000)]
    queries_1 = [("rank", rng.randint(0, n - 1)) for _ in range(100000)]

    initial_bits_2 = [1] * n
    ops_2 = [("clear", rng.randint(0, n)) for _ in range(100000)]
    queries_2 = [("rank", rng.randint(0, n - 1)) for _ in range(100000)]

    initial_bits_3 = [1 if i % 7 == 0 else 0 for i in range(n)]
    ops_3 = [("clear", rng.randint(0, n)) for _ in range(100000)]
    queries_3 = [("rank", rng.randint(0, n - 1)) for _ in range(100000)]

    return [
        (n, initial_bits_1, ops_1, queries_1),
        (n, initial_bits_2, ops_2, queries_2),
        (n, initial_bits_3, ops_3, queries_3),
    ]
