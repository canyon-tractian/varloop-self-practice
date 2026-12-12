import random

SPEC = '''
Task: offline_prefix_xor_nearest_neighbor_batch(values, queries)

Given a list `values` of n nonnegative integers and a list `queries` of q triples `(l, r, x)`, where 0 <= l <= r < n, solve each query independently.

For query `(l, r, x)`, form the prefix XORs over the subarray `values[l:r+1]`:
`p_j = values[l] xor values[l+1] xor ... xor values[j]`, for `j = l, ..., r`.
Find `p` in `{p_l, ..., p_r}` that minimizes the Hamming distance `popcount(x xor p)`, the number of bit positions where `x` and `p` differ. If several prefix XORs attain the minimum distance, choose the smallest prefix xor value. Return `(distance, chosen_prefix_xor)`.

Return a list of q tuples `(distance, chosen_prefix_xor)`, in query order.

Input limits: `0 <= n <= 30000`, `0 <= q <= 30000`, `0 <= values[i] < 2^20`, `0 <= x < 2^20`, and `0 <= l <= r < n`. All queries are valid. The solution must handle `n = q = 30000` in about one second.

Worked example:
values = [3, 1, 2]
queries = [(0, 2, 5), (1, 2, 4)]
For query 1, prefix xors are `3`, `3 xor 1 = 2`, `3 xor 1 xor 2 = 0`. Distances to `5` are `2` for `3`, `3` for `2`, and `2` for `0`; the tie between `3` and `0` is broken by choosing `0`. For query 2, prefix xors are `1` and `1 xor 2 = 3`; distances to `4` are `2` and `3`, so choose `1`.
Expected return: [(2, 0), (2, 1)]
'''

ENTRY = "offline_prefix_xor_nearest_neighbor_batch"

def brute(values, queries):
    result = []
    for l, r, x in queries:
        p = 0
        best_dist = None
        best_p = None
        for j in range(l, r + 1):
            p ^= values[j]
            dist = bin(x ^ p).count("1")
            if best_dist is None or dist < best_dist or (dist == best_dist and p < best_p):
                best_dist = dist
                best_p = p
        result.append((best_dist, best_p))
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 0)]),
        ([5], [(0, 0, 3)]),
        ([1, 2, 3], [(0, 2, 0)]),
        ([7, 7, 7], [(0, 2, 0)]),
        ([1, 1, 1], [(0, 2, 1)]),
        ([0, 0, 0], [(0, 2, 15)]),
        ([9, 6, 3], [(0, 2, 5), (0, 0, 9), (1, 1, 6), (2, 2, 3)]),
        ([15, 8, 4, 2, 1], [(0, 4, 0), (0, 4, 31), (2, 3, 6)]),
        ([2 ** 19, 2 ** 19 - 1, 1], [(0, 2, 2 ** 19 - 1)]),
        ([0, 2 ** 20 - 1], [(0, 1, 2 ** 20 - 1)]),
        ([10, 20, 30, 40], [(0, 3, 25), (1, 2, 10)]),
    ]
    for _ in range(18):
        n = rng.randint(1, 5)
        values = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 15)
            queries.append((l, r, x))
        cases.append((values, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        q = 30000
        values = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 2 ** 20 - 1)
            queries.append((l, r, x))
        cases.append((values, queries))
    return cases
