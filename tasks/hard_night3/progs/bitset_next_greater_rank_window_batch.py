SPEC = '''
bitset_next_greater_rank_window_batch(n, bits, values, queries)

Task:
- bits is a list of n integers, each 0 or 1.
- values is a list of n nonnegative integers.
- queries is a list of (i, k), where 0 <= i < n and k is a positive integer.
- Let S be the list of indices j in [0, n) with bits[j] == 1, in increasing order.
- For query (i, k), let S_i be the list of indices in S that are >= i.
  - If len(S_i) < k, the answer for that query is None.
  - Otherwise let p = S_i[k - 1].
- Let z = values[i] xor values[p].
- Let popcount(z) be the number of 1-bits in the binary representation of z.
- Let freq be the number of indices q in S with q <= p and values[q] == values[p].
- The answer for query (i, k) is the tuple (p, popcount(z), freq).
- Return a list with one answer per query, in the same order as queries.

Limits:
- 0 <= n <= 200000.
- 0 <= len(queries) <= 20000.
- 0 <= values[j] < 2**32.
- k is at least 1.
- A correct solution must handle the largest inputs in about one second.

Worked example:
n = 5
bits = [1, 0, 1, 0, 1]
values = [1, 2, 1, 2, 1]
queries = [(0, 1), (0, 2), (0, 3), (0, 4)]
S = [0, 2, 4]
Answers:
(0, 0, 1)
(2, 0, 2)
(4, 0, 3)
None
'''

ENTRY = "bitset_next_greater_rank_window_batch"

def brute(n, bits, values, queries):
    S = [j for j in range(n) if bits[j] == 1]
    answers = []
    for i, k in queries:
        S_i = [j for j in S if j >= i]
        if len(S_i) < k:
            answers.append(None)
            continue
        p = S_i[k - 1]
        z = values[i] ^ values[p]
        popcount = bin(z).count("1")
        freq = sum(1 for q in S if q <= p and values[q] == values[p])
        answers.append((p, popcount, freq))
    return answers

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [0], [5], [(0, 1)]),
        (1, [1], [5], [(0, 1)]),
        (2, [1, 1], [3, 3], [(0, 1), (0, 2), (1, 1), (0, 3)]),
        (3, [1, 1, 1], [1, 2, 1], [(0, 1), (0, 2), (0, 3), (2, 1)]),
        (4, [0, 1, 0, 1], [9, 9, 9, 9], [(0, 1), (0, 2), (1, 1), (3, 1), (0, 3)]),
        (5, [1, 0, 1, 0, 1], [0, 0, 0, 0, 0], [(0, 1), (0, 2), (0, 3), (4, 1), (0, 4)]),
        (6, [1, 1, 0, 1, 0, 1], [15, 15, 0, 15, 0, 15], [(0, 1), (0, 2), (0, 3), (0, 4), (5, 1)]),
        (2, [1, 0], [2 ** 32 - 1, 0], [(0, 1)]),
        (2, [0, 1], [0, 2 ** 32 - 1], [(0, 1)]),
        (3, [1, 1, 1], [7, 8, 15], [(0, 1), (1, 1), (2, 1)]),
        (4, [1, 0, 1, 0], [5, 5, 5, 5], [(0, 1), (0, 2), (2, 1), (0, 3)]),
    ]
    for _ in range(18):
        n = rng.randint(1, 10)
        bits = [rng.randint(0, 1) for _ in range(n)]
        values = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 5)):
            queries.append((rng.randrange(n), rng.randint(1, 3)))
        cases.append((n, bits, values, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        bits = [1 if rng.random() < 0.5 else 0 for _ in range(n)]
        values = [rng.randint(0, 2 ** 32 - 1) for _ in range(n)]
        queries = [(rng.randrange(n), rng.randint(1, 5)) for _ in range(20000)]
        cases.append((n, bits, values, queries))
    return cases
