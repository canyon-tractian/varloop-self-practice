import random

SPEC = '''
weighted_prefix_xor_nearest_neighbor_batch(a, weights, queries)

Given list a of n nonnegative integers, list weights of n nonnegative integers, and list queries of q nonnegative integers. All a_i and queries[j] are integers in [0, 2^10) (bit_length at most 10). weights[i] are nonnegative integers up to 10^9.

Define the prefix xor p_i = a_0 xor a_1 xor ... xor a_i for i = 0, ..., n-1. For a query x, the cost of prefix i is weights[i] * popcount(p_i xor x), where popcount is the number of 1 bits in the integer.

Return a list ans of length q, in the same order as queries: for each query, the smallest index i in [0, n) that attains the minimum cost. If several prefixes attain the minimum cost, choose the smallest index.

Limits: 1 <= n, q <= 100000. The largest cases have n = q = 100000 and all a_i and queries[j] below 1024. A correct solution must handle those largest cases in about a second.

Worked example:
a = [1, 1, 2]
weights = [5, 1, 2]
queries = [0, 1]

Prefix xors are p_0 = 1, p_1 = 0, p_2 = 2.
For query 0: costs are i=0: 5*popcount(1)=5, i=1: 1*popcount(0)=0, i=2: 2*popcount(2)=2. Minimum is at i=1.
For query 1: costs are i=0: 5*popcount(0)=0, i=1: 1*popcount(1)=1, i=2: 2*popcount(3)=4. Minimum is at i=0.
Return [1, 0].
'''

ENTRY = "weighted_prefix_xor_nearest_neighbor_batch"


def brute(a, weights, queries):
    n = len(a)
    prefixes = []
    cur = 0
    for x in a:
        cur ^= x
        prefixes.append(cur)

    ans = []
    for x in queries:
        best_cost = None
        best_idx = None
        for i, p in enumerate(prefixes):
            cost = weights[i] * (p ^ x).bit_count()
            if best_cost is None or cost < best_cost or (cost == best_cost and i < best_idx):
                best_cost = cost
                best_idx = i
        ans.append(best_idx)
    return ans


def gen_small(rng):
    cases = [
        ([0], [5], [0]),
        ([1], [1], [1]),
        ([1], [1], [0]),
        ([1, 1], [1, 1], [0]),
        ([1, 1], [1, 1], [1]),
        ([1, 1, 2], [5, 1, 2], [0, 1]),
        ([1, 3], [1, 1], [3]),
        ([1, 1, 1], [5, 1, 2], [1]),
        ([5, 7], [0, 100], [3]),
        ([1023], [10**9], [1023]),
        ([1023], [10**9], [0]),
        ([1, 2, 3], [1, 1, 1], [0, 0, 0, 0, 0]),
        ([2, 3, 1], [2, 2, 2], [1, 2, 3]),
        ([4, 4, 4], [7, 7, 7], [4]),
        ([8, 9, 10], [3, 1, 2], [1, 2, 3, 4]),
        ([6, 3, 5], [1, 4, 2], [6, 3, 5]),
        ([0, 0, 0], [9, 8, 7], [0]),
        ([15, 15, 15], [1, 2, 3], [15]),
        ([7, 11, 13], [5, 5, 5], [7, 11, 13]),
        ([9, 6], [2, 2], [15]),
    ]
    for _ in range(12):
        n = rng.randint(1, 5)
        q = rng.randint(1, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        weights = [rng.randint(0, 3) for _ in range(n)]
        queries = [rng.randint(0, 7) for _ in range(q)]
        cases.append((a, weights, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        q = 100000
        a = [rng.randint(0, 1023) for _ in range(n)]
        weights = [rng.randint(1, 1000) for _ in range(n)]
        queries = [rng.randint(0, 1023) for _ in range(q)]
        cases.append((a, weights, queries))
    return cases
