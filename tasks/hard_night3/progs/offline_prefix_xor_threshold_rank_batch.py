SPEC = '''
offline_prefix_xor_threshold_rank_batch(a, queries)

Given a list a of n nonnegative integers and a list queries of q nonnegative integers, compute the prefix xor p_i = a_0 xor a_1 xor ... xor a_i for i = 0..n-1. For each query v, return the number of prefix-xor values p_i that are at most v. Return a list of q integers, one per query, in the same order as queries.

Rules:
- a and queries are plain Python lists of ints.
- 0 <= a_i and 0 <= v < 2**31.
- n and q are at most 200000.
- The solution must handle the largest sizes in about a second.
- Brute force is not acceptable for large inputs.

Example:
a = [1, 2, 3]
queries = [0, 1, 2, 3, 4]
prefix xors = [1, 3, 0]
counts = [1, 2, 2, 3, 3]
return [1, 2, 2, 3, 3]
'''

ENTRY = "offline_prefix_xor_threshold_rank_batch"

def brute(a, queries):
    prefix = []
    cur = 0
    for x in a:
        cur ^= x
        prefix.append(cur)
    out = []
    for v in queries:
        out.append(sum(1 for x in prefix if x <= v))
    return out

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [0, 5, 2**31 - 1]),
        ([0], [0]),
        ([5], [4, 5, 6]),
        ([7], [0, 7, 8]),
        ([1, 1], [0, 1, 2]),
        ([3, 3, 3], [0, 3, 4]),
        ([2**31 - 1], [2**31 - 1, 2**31]),
        ([0, 0, 0], [0, 1]),
        ([5, 5, 5, 5], [0, 5, 6]),
        ([1, 2, 3], [0, 1, 2, 3, 4]),
        ([9, 9, 1], [0, 1, 9, 10]),
        ([15, 15, 15, 15, 15], [0, 15, 16]),
        ([2, 3, 1], [2, 3, 4]),
        ([4, 4, 4], [3, 4, 5]),
        ([8, 8, 8, 8, 8, 8], [0, 8, 9]),
        ([6, 7, 8, 9], [0, 9, 10]),
        ([10, 11, 12], [10, 11, 12, 13]),
        ([13, 14, 15], [13, 14, 15, 16]),
        ([20, 21, 22], [20, 21, 22, 23]),
        ([2**31 - 1, 2**31 - 1], [2**31 - 1, 2**31]),
        ([2**31 - 1, 1], [0, 1, 2**31 - 1]),
        ([1, 2**31 - 1], [0, 2**31 - 1, 2**31]),
        ([0, 2**31 - 1, 0], [0, 2**31 - 1]),
        ([5, 10, 15, 20], [5, 10, 15, 20, 25]),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        queries = [rng.randint(0, 20) for _ in range(m)]
        tuples.append((a, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        q = 200000
        a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        queries = [rng.randint(0, 2**31 - 1) for _ in range(q)]
        tuples.append((a, queries))
    return tuples
