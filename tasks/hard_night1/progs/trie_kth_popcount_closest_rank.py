import random
import math

SPEC = '''
trie_kth_popcount_closest_rank(b, cap, queries)

You are given:
- b: number of bits, an integer with 1 <= b <= 60.
- cap: a nonnegative integer with 0 <= cap <= b.
- queries: a list of [q, r] pairs, where 0 <= q < 2**b and r is an integer >= 1.
  len(queries) <= 200.

For an integer x, popcount(x) is the number of 1 bits in its b-bit binary representation.
For two b-bit masks x and q, hamming(x, q) = popcount(x XOR q).

For each query (q, r):
1. Candidate set C = { x in [0, 2**b) : popcount(x) <= cap }.
2. Order C by (hamming(x, q), x), ascending. Ties are broken by smaller mask value first.
3. If r > |C|, append -1 to the answer. Otherwise let y be the r-th element of that order, 1-based.
4. Return the 1-based rank of y inside C under the order (popcount(x), x), ascending.
   Equivalently, rank(y) = 1 + |{ z in C : (popcount(z), z) < (popcount(y), y) }|.

The function returns a list of integers, one per query, in the same order as queries.

Input size limits: b up to 60, cap up to b, up to 200 queries. The solution must handle the largest sizes in about one second. Python integers may be arbitrarily large.

Worked example:
trie_kth_popcount_closest_rank(3, 1, [[5, 2]])
Candidates with popcount <= 1 are {0, 1, 2, 4}. With q = 5, distances are:
0 -> 2, 1 -> 1, 2 -> 3, 4 -> 1.
Ordered by (distance, mask): [1, 4, 0, 2]. The 2nd candidate is y = 4.
Rank of y = 4 under (popcount, mask): one candidate has popcount < 1 (x = 0), and two popcount-1 candidates are below 4 (x = 1, 2).
So rank = 1 + 1 + 2 = 4.
Return value: [4].
'''

ENTRY = "trie_kth_popcount_closest_rank"

def brute(b, cap, queries):
    def pc(x):
        return bin(x).count('1')

    masks = list(range(1 << b))
    cand = [x for x in masks if pc(x) <= cap]
    out = []
    for item in queries:
        q, r = item
        ordered = sorted(cand, key=lambda x: (pc(x ^ q), x))
        if r < 1 or r > len(ordered):
            out.append(-1)
            continue
        y = ordered[r - 1]
        p = pc(y)
        rank = 1 + sum(1 for z in cand if (pc(z), z) < (p, y))
        out.append(rank)
    return out

def gen_small(rng):
    cases = [
        (1, 0, [[0, 1]]),
        (1, 0, [[1, 1]]),
        (1, 1, [[0, 1]]),
        (1, 1, [[0, 2]]),
        (1, 1, [[1, 2]]),
        (2, 0, [[3, 1], [3, 2]]),
        (2, 1, [[0, 1], [0, 2], [0, 3], [0, 4]]),
        (2, 1, [[1, 1], [1, 2], [1, 3]]),
        (2, 2, [[3, 1], [3, 4]]),
        (2, 2, [[0, 1], [0, 2], [0, 3], [0, 4]]),
        (3, 1, [[5, 2]]),
        (3, 1, [[5, 4]]),
        (3, 2, [[7, 1], [7, 5]]),
        (3, 3, [[7, 1], [7, 8]]),
        (3, 0, [[7, 1], [7, 2]]),
        (4, 2, [[9, 3], [9, 10]]),
        (4, 4, [[15, 1], [15, 16]]),
        (2, 1, []),
        (1, 1, [[0, 1], [1, 1]]),
        (3, 1, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5]]),
    ]
    while len(cases) < 25:
        b = rng.randint(1, 4)
        cap = rng.randint(0, b)
        nq = rng.randint(0, 3)
        queries = []
        for _ in range(nq):
            q = rng.randint(0, (1 << b) - 1)
            r = rng.randint(1, 6)
            queries.append([q, r])
        cases.append((b, cap, queries))
    return cases

def gen_large(rng):
    b = 60
    cap = 30
    total = sum(math.comb(b, i) for i in range(cap + 1))
    cases = []
    for _ in range(3):
        queries = []
        for _ in range(150):
            q = rng.getrandbits(b)
            if rng.random() < 0.05:
                r = total + 1
            else:
                r = rng.randint(1, total)
            queries.append([q, r])
        cases.append((b, cap, queries))
    return cases
