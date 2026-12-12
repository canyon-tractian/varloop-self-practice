SPEC = '''
nearest_xor_basis_offline_batch(A, queries)

You are given a growing array A of integers and an offline list of range queries.
Each query is a triple (l, r, x), where 0 <= l <= r < len(A) and 0 <= x <= 15.
Query j (0-based) is asked at asking position j.

For query j, consider every index i in [l, r]. Define xor_difference(a, x) as the number of 1 bits in the binary representation of (a XOR x). Return the value A[i] that minimizes xor_difference(A[i], x). Among all indices i in [l, r] achieving that minimal xor_difference, choose the one whose index is closest to the query asking position j, i.e. minimizes abs(i - j). If still tied, choose the smaller index i. Return only the chosen value A[i].

The function returns a list of integers, one per query, in query order.

Input size limits: len(A) <= 50000, len(queries) <= 50000, every A[i] and every x is in [0, 15]. The largest cases must be handled in about a second.

Worked example:
A = [1, 2, 3]
queries = [(0, 2, 3), (0, 2, 0)]
Query 0: costs are A[0]^3=2 -> 1 bit, A[1]^3=1 -> 1 bit, A[2]^3=0 -> 0 bits. Best is A[2]=3.
Query 1: costs are A[0]^0=1 -> 1 bit, A[1]^0=2 -> 1 bit, A[2]^0=3 -> 2 bits. The cost-1 candidates are index 0 with distance 1 and index 1 with distance 0, so index 1 is chosen, value 2.
Return [3, 2].
'''

ENTRY = "nearest_xor_basis_offline_batch"

def brute(A, queries):
    result = []
    for j, query in enumerate(queries):
        l, r, x = query
        best_key = None
        best_value = None
        for i in range(l, r + 1):
            a = A[i]
            cost = bin(a ^ x).count("1")
            key = (cost, abs(i - j), i)
            if best_key is None or key < best_key:
                best_key = key
                best_value = a
        result.append(best_value)
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 0)]),
        ([15], [(0, 0, 15)]),
        ([15], [(0, 0, 0)]),
        ([1, 2], [(0, 1, 3)]),
        ([1, 2], [(0, 1, 3), (0, 1, 3)]),
        ([5, 5], [(0, 1, 0)]),
        ([0, 15], [(0, 1, 15)]),
        ([7, 8], [(0, 1, 15)]),
        ([3, 3, 3], [(0, 2, 1)]),
        ([9, 6], [(0, 1, 15)]),
        ([9, 6], [(0, 1, 15), (0, 1, 15)]),
        ([4, 5], [(0, 1, 1)]),
        ([12, 3], [(0, 1, 15)]),
        ([8, 1, 2, 4], [(0, 3, 7)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        A = [rng.randint(0, 15) for _ in range(n)]
        q = 0 if n == 0 else rng.randint(0, 5)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 15)
            queries.append((l, r, x))
        cases.append((A, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        A = [rng.randint(0, 15) for _ in range(n)]
        queries = [(0, n - 1, rng.randint(0, 15)) for _ in range(50000)]
        cases.append((A, queries))
    return cases
