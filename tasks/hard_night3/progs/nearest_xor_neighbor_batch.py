SPEC = '''nearest_xor_neighbor_batch(a, queries, window):
Compute the nonempty prefix-XOR values p_i = a[0] xor a[1] xor ... xor a[i] for i = 0..len(a)-1.
For each query integer x in queries, find a prefix-XOR value p that minimizes x xor p.
If the minimum distance is <= window, return p; otherwise return -1.
Return a list of the same length as queries. Duplicate prefix values are ignored.
Input limits: 0 <= len(a) <= 200000, 0 <= len(queries) <= 200000, all integers are 30-bit values in [0, 2**30), and 0 <= window < 2**30.
Worked example: a=[1, 2, 3], queries=[2, 4], window=1.
Prefix values are [1, 3, 0]. For x=2 the closest prefix value is 3 with distance 1, so return 3. For x=4 the closest prefix value is 0 with distance 4 > 1, so return -1.
Return [3, -1].
'''

ENTRY = "nearest_xor_neighbor_batch"

def brute(a, queries, window):
    pref = []
    acc = 0
    for v in a:
        acc ^= v
        pref.append(acc)
    out = []
    for x in queries:
        best_d = None
        best_p = None
        for p in pref:
            d = x ^ p
            if best_d is None or d < best_d:
                best_d = d
                best_p = p
        if best_d is not None and best_d <= window:
            out.append(best_p)
        else:
            out.append(-1)
    return out

def gen_small(rng):
    return [
        ([], [], 0),
        ([], [0, 1, 2**30 - 1], 2**30 - 1),
        ([0], [0], 0),
        ([0], [1], 0),
        ([0], [1], 1),
        ([1], [1], 0),
        ([1], [2], 1),
        ([1, 2, 3], [2, 4], 1),
        ([1, 2, 3], [0], 0),
        ([5, 5], [5], 5),
        ([5, 5], [0], 5),
        ([7, 7, 7], [7], 0),
        ([7, 7, 7], [7], 7),
        ([2**30 - 1], [2**30 - 1], 0),
        ([2**30 - 1], [0], 2**30 - 1),
        ([2**30 - 1], [0], 2**30 - 2),
        ([3, 6, 9], [0, 3, 6, 9, 15], 15),
        ([1, 1, 1, 1], [0, 1], 1),
        ([8, 4, 2, 1], [15, 0], 15),
        ([10, 20, 30], [5, 25], 0),
        ([10, 20, 30], [5, 25], 2**30 - 1),
        ([2, 3, 1], [0], 3),
        ([2, 3, 1], [2], 0),
        ([2, 3, 1], [3], 0),
        ([2, 3, 1], [1], 0),
        ([9, 9, 9, 9], [9], 9),
        ([9, 9, 9, 9], [0], 9),
        ([12, 8, 4], [4], 0),
        ([12, 8, 4], [12], 0),
        ([12, 8, 4], [8], 0),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        q = 200000
        a = [rng.randrange(0, 2**30) for _ in range(n)]
        queries = [rng.randrange(0, 2**30) for _ in range(q)]
        window = rng.choice([0, 1, 2**30 - 1])
        cases.append((a, queries, window))
    return cases
