SPEC = '''
range_minimum_xor_query(A, queries)

You are given an integer array A of length n and a list of queries. Each query is a triple [l, r, x], where l and r are 0-based inclusive indices into A and x is an integer query parameter.

For every query, consider the subarray A[l:r+1]. Find the index i in [l, r] whose value A[i] has minimum bitwise XOR with x, i.e. minimize A[i] ^ x. If several indices attain the minimum XOR, return the smallest such index.

Return a list of integers, one per query, in the same order as queries.

Rules:
- 0 <= n <= 50000.
- 0 <= q <= 50000, where q is len(queries).
- 0 <= A[i] <= 65535.
- 0 <= x <= 65535.
- Every query is valid: 0 <= l <= r < n.
- If A is empty, queries is empty and the return value is [].
- The solution must handle the largest sizes in about a second.

Worked example:
A = [5, 1, 6, 2]
queries = [[0, 3, 7], [1, 2, 0], [0, 0, 5]]
Returns [2, 1, 0].
Reason: for [0, 3] and x = 7, the XORs are 2, 6, 1, 5, so the minimum is 1 at index 2; for [1, 2] and x = 0, the minimum XOR is 1 at index 1; for [0, 0] and x = 5, the XOR is 0 at index 0.
'''

ENTRY = "range_minimum_xor_query"

def brute(A, queries):
    answers = []
    for query in queries:
        l, r, x = query
        best_xor = None
        best_index = None
        for i in range(l, r + 1):
            cur = A[i] ^ x
            if best_xor is None or cur < best_xor:
                best_xor = cur
                best_index = i
        answers.append(best_index)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [[0, 0, 0]]),
        ([7], [[0, 0, 7]]),
        ([0, 0, 0], [[0, 2, 0]]),
        ([3, 3, 3], [[0, 2, 3]]),
        ([1, 2, 3], [[0, 2, 1]]),
        ([5, 5, 7], [[0, 2, 5]]),
        ([0, 65535, 1234], [[0, 2, 65535]]),
        ([65535, 0, 65535], [[0, 1, 65535]]),
        ([10, 20, 30, 40], [[0, 3, 15]]),
        ([1, 2, 4, 8, 16], [[0, 4, 7]]),
        ([9, 9, 1], [[0, 2, 1]]),
        ([2, 2, 2, 2], [[1, 3, 2]]),
        ([4, 8, 12], [[0, 2, 15]]),
        ([0, 1, 2, 3, 4], [[1, 3, 3]]),
        ([65535, 65534, 65533], [[0, 2, 65534]]),
        ([6, 7, 8], [[0, 2, 15]]),
        ([1, 1, 2, 2], [[0, 3, 3]]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        A = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            x = rng.randint(0, 15)
            queries.append([l, r, x])
        cases.append((A, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        q = 50000
        A = [rng.randrange(65536) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            x = rng.randrange(65536)
            queries.append([l, r, x])
        cases.append((A, queries))
    return cases
