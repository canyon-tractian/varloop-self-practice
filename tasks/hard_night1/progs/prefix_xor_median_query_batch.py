SPEC = '''
prefix_xor_median_query_batch(a, queries)

Given a list `a` of `n` non-negative integers and a list `queries` of inclusive 0-based index pairs `[l, r]`, answer each query.

Let `A[0] = 0` and `A[k] = a[0] ^ a[1] ^ ... ^ a[k - 1]` for `1 <= k <= n`.
For a query `[l, r]`, let `m = r - l + 1`. The prefix-XOR multiset of the range is

`P = { A[l] ^ A[k] : k = l + 1, ..., r + 1 }`.

Sort `P` ascending as `v[1] <= ... <= v[m]`. The XOR median prefix value is `s = v[(m + 1) // 2]` when `m` is odd, otherwise `s = v[m // 2]`, i.e. the lower of the two middle values.

Return a list with one `[parity, popcount]` pair per query, in the same order as `queries`, where `parity = s & 1` and `popcount` is the number of 1 bits in the binary representation of `s`.

Input limits: `0 <= n <= 10000`, `0 <= len(queries) <= 10000`, `0 <= a[i] < 4096`, and every query satisfies `0 <= l <= r < n`; if `n == 0`, `queries` is empty. The solution must handle the largest inputs in about one second.

Worked example:
`a = [1, 2, 3, 4, 5]`
`queries = [[0, 4], [1, 3]]`
`A = [0, 1, 3, 0, 4, 1]`.
For `[0, 4]`, `P = {1, 3, 0, 4, 1}`, sorted `[0, 1, 1, 3, 4]`, `s = 1`, pair `[1, 1]`.
For `[1, 3]`, `P = {1 ^ 3, 1 ^ 0, 1 ^ 4} = {2, 1, 5}`, sorted `[1, 2, 5]`, `s = 2`, pair `[0, 1]`.
Return `[[1, 1], [0, 1]]`.
'''

ENTRY = "prefix_xor_median_query_batch"

def brute(a, queries):
    n = len(a)
    A = [0] * (n + 1)
    for i, x in enumerate(a):
        A[i + 1] = A[i] ^ x
    answers = []
    for query in queries:
        l, r = query
        m = r - l + 1
        values = [A[l] ^ A[k] for k in range(l + 1, r + 2)]
        values.sort()
        if m % 2 == 1:
            s = values[(m - 1) // 2]
        else:
            s = values[m // 2 - 1]
        answers.append([s & 1, bin(s).count("1")])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [[0, 0]]),
        ([4095], [[0, 0]]),
        ([1], [[0, 0]]),
        ([0, 0, 0, 0], [[0, 3], [0, 1], [1, 2], [2, 3], [0, 0], [3, 3]]),
        ([7, 7, 7, 7, 7], [[0, 4], [0, 2], [1, 3]]),
        ([1, 2, 3, 4, 5], [[0, 4], [1, 3], [0, 0], [4, 4]]),
        ([15, 10, 5, 15, 10], [[0, 4], [0, 2], [2, 4], [1, 3]]),
        ([0, 1, 2, 3, 4, 5, 6, 7], [[0, 7], [2, 5], [0, 3], [4, 7]]),
        ([255, 255, 0, 255], [[0, 3], [0, 1], [2, 3]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            queries.append([l, r])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 10000
        a = [rng.randint(0, 4095) for _ in range(n)]
        queries = []
        for _ in range(10000):
            l = rng.randint(0, 1000)
            r = rng.randint(n - 1001, n - 1)
            queries.append([l, r])
        cases.append((a, queries))
    return cases
