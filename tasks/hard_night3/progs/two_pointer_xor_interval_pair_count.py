SPEC = '''
two_pointer_xor_interval_pair_count(arr, queries)

Given a list arr of nonnegative integers and a list queries of [l, r, d], count pairs (i, j) with l <= i < j <= r whose bitwise xor arr[i] ^ arr[j] is at least d.

Return a list of integers, one for each query, in the same order.

Rules:
- arr may be empty.
- Each query satisfies 0 <= l <= r < len(arr), 0 <= d < 2^20, and 0 <= arr[i] < 2^20.
- xor means bitwise xor.
- Pairs are ordered by index: i < j.
- The comparison is inclusive: xor == d counts.

Input size limits:
- 0 <= len(arr) <= 1000
- 0 <= len(queries) <= 1000
- The solution must handle the largest sizes in about a second.

Worked example:
arr = [1, 2, 3]
queries = [[0, 2, 2]]
Pairs: (0, 1): 1 ^ 2 = 3 >= 2; (0, 2): 1 ^ 3 = 2 >= 2; (1, 2): 2 ^ 3 = 1 < 2.
Return [2].
'''

ENTRY = "two_pointer_xor_interval_pair_count"

def brute(arr, queries):
    res = []
    for q in queries:
        l, r, d = q
        cnt = 0
        for i in range(l, r):
            ai = arr[i]
            for j in range(i + 1, r + 1):
                if (ai ^ arr[j]) >= d:
                    cnt += 1
        res.append(cnt)
    return res

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [[0, 0, 0]]),
        ([5], [[0, 0, 1]]),
        ([1, 2, 3], [[0, 2, 2]]),
        ([1, 2, 3], [[0, 2, 0]]),
        ([1, 2, 3], [[0, 2, 4]]),
        ([7, 7, 7], [[0, 2, 0]]),
        ([0, 0, 0], [[0, 2, 0]]),
        ([5, 5], [[0, 1, 0]]),
        ([5, 5], [[0, 1, 1]]),
        ([1, 3, 5], [[0, 2, 4]]),
        ([1, 3, 5], [[0, 2, 5]]),
        ([8, 9, 10], [[0, 2, 1]]),
        ([1, 2, 4, 8], [[0, 3, 8]]),
        ([1, 2, 4, 8], [[0, 3, 9]]),
        ([15, 0, 15], [[0, 2, 15]]),
        ([2, 3, 5, 6], [[0, 3, 3]]),
        ([2, 3, 5, 6], [[1, 2, 4]]),
        ([2, 3, 5, 6], [[0, 1, 6]]),
        ([2, 3, 5, 6], [[2, 3, 1]]),
        ([10, 20, 30, 40], [[0, 3, 100]]),
        ([10, 20, 30, 40], [[0, 3, 0]]),
        ([1, 2, 3, 4, 5], [[0, 4, 7]]),
        ([1, 2, 3, 4, 5], [[1, 3, 3]]),
        ([1, 2, 3, 4, 5], [[0, 0, 0]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        arr = [rng.randint(0, 15) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(0, 4)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            d = rng.randint(0, 15)
            queries.append([l, r, d])
        cases.append((arr, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        arr = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        queries = []
        for _ in range(1000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            d = rng.randint(0, (1 << 20) - 1)
            queries.append([l, r, d])
        cases.append((arr, queries))
    return cases
