import random
import itertools

SPEC = '''streaming_xor_rank_insert_query(inserts, queries)
inserts: list of n nonnegative integers, each < 2^20, inserted in the given order.
queries: list of (k, t), where 1 <= k <= 3 and 0 <= t < 2^20.
For each query, consider every k-element subset of the inserted multiset. Equal values are distinct elements. Compute x as the xor of the chosen values. Return the number of such subsets whose x is <= t. Return a list of integers, one per query, in query order. If k > n, return 0 for that query.
Limits: n <= 1200, len(queries) <= 80, values < 2^20. The three largest cases must finish in about one second. Brute force is not acceptable for large inputs.
Worked example: inserts=[1, 2, 3], queries=[(2, 3), (3, 7), (1, 2)].
Pair xors are 1^2=3, 1^3=2, 2^3=1; all three are <= 3, so the first answer is 3.
The only triple xor is 1^2^3=0 <= 7, so the second answer is 1.
Single xors are 1, 2, 3; those <= 2 are 1 and 2, so the third answer is 2.
Return [3, 1, 2].'''

ENTRY = "streaming_xor_rank_insert_query"

def brute(inserts, queries):
    n = len(inserts)
    answers = []
    for k, t in queries:
        if k < 1 or k > n:
            answers.append(0)
            continue
        count = 0
        for idxs in itertools.combinations(range(n), k):
            x = 0
            for i in idxs:
                x ^= inserts[i]
            if x <= t:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = []
    cases.append(([], [(1, 0), (2, 5)]))
    cases.append(([7], [(1, 7), (1, 6), (2, 100)]))
    cases.append(([1, 2, 3], [(2, 3), (3, 7), (1, 2)]))
    cases.append(([0, 0, 0], [(2, 0), (3, 0), (1, 0)]))
    cases.append(([0, 2 ** 20 - 1], [(2, 2 ** 20 - 1), (1, 0)]))
    cases.append(([5, 5, 5, 5], [(2, 0), (3, 5), (4, 0)]))
    cases.append(([1, 2, 3, 4], [(2, 1), (2, 2), (3, 4), (4, 15)]))
    cases.append(([9, 9, 3], [(2, 12), (3, 12)]))
    cases.append(([15, 15, 0, 8], [(2, 15), (3, 15), (4, 15)]))
    while len(cases) < 30:
        n = rng.randint(0, 6)
        inserts = [rng.randint(0, 15) for _ in range(n)]
        m = rng.randint(1, 4)
        queries = []
        for _ in range(m):
            k = rng.randint(1, 3)
            t = rng.randint(0, 15)
            queries.append((k, t))
        cases.append((inserts, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1200
        inserts = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        queries = []
        for _ in range(80):
            k = 3
            t = rng.randint(0, 2 ** 20 - 1)
            queries.append((k, t))
        cases.append((inserts, queries))
    return cases
